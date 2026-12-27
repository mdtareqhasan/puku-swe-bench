"""Generate the SWE-bench Verified report PDF for task sympy__sympy-16792 (position 458)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-458-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 458"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-16792"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "09786a173e7a0a488f46dd6000177c23e5d24eed (verified via git rev-parse HEAD)"],
    ["Env setup commit", "70381f282f2d9d039da860e391fe51649df2779d"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl; problem_statement sha256 prefix 48b3d6d8e3dd — matches the allocation record"],
    ["FAIL_TO_PASS", "test_ccode_unused_array_arg (sympy/utilities/tests/test_codegen.py — the official test patch adds a case where MatrixSymbol('x', 2, 1) does not appear in the output and asserts the generated C prototype is double test(double *x))"],
    ["PASS_TO_PASS", "54 official tests in sympy/utilities/tests/test_codegen.py (test_Routine_argument_order … test_c_with_printer)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;autowrap with cython backend fails when array arguments "
    "do not appear in wrapped expr — When using the cython backend for autowrap, it appears that the code is "
    "not correctly generated when the function in question has array arguments that do not appear in the final "
    "expression. A minimal counterexample is: <font face='Courier'>x = MatrixSymbol('x', 2, 1); expr = 1.0; "
    "f = autowrap(expr, args=(x,), backend='cython'); f(np.array([[1.0, 2.0]]))</font>. This should of course "
    "return 1.0 but instead fails with <font face='Courier'>TypeError: only size-1 arrays can be converted to "
    "Python scalars</font>. A little inspection reveals that this is because the corresponding C function is "
    "generated with an incorrect signature: <font face='Courier'>double autofunc(double x) { ... }</font> "
    "(x should be <font face='Courier'>double *</font>, not <font face='Courier'>double</font> in this case). "
    "I've found that this error won't occur so long as expr depends at least in part on each argument. This may "
    "seem like a silly issue, but in interfacing with external libraries one often needs functions to have a "
    "pre-defined signature regardless of whether a given argument contributes to the output. I think I've "
    "identified the problem in codegen and will suggest a PR shortly.&quot; The complete verbatim text was "
    "preserved in the dataset mirror and submitted to the agent unmodified (no hints, no suggested solution).",
    BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-458/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "09786a173e7a0a488f46dd6000177c23e5d24eed — `git rev-parse HEAD` matched; working tree clean at checkout"],
    ["Environment", "Python 3.9 venv (.venv-test), pytest 7.4.4, hypothesis 6.82.0, py 1.11.0 shim (sympy 1.5 still calls py.test), era-compatible mpmath 1.1.0 (environment choices only, no source workaround); repo used in-place (imports as sympy 1.5.dev). Cython/numpy were not installed locally, so the end-to-end autowrap build was not executed — the generated C and Cython sources were inspected instead."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Puku-ai 2.7 Auto (recorded by the tester for this cycle); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T08:10:45Z"],
    ["End (UTC)", "2026-12-27T08:32:17Z"],
    ["Elapsed time", "21 m 32 s (solve + local verification + official verifier span; clone/venv prep preceded the timer as a workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: the redundant-argument branch of <font face='Courier'>CodeGen.routine</font> in "
    "sympy/utilities/codegen.py (+11/−1, 1 file). When the caller supplies an "
    "<font face='Courier'>argument_sequence</font> containing a symbol that does not appear in the "
    "expression, the code creates a bare <font face='Courier'>InputArgument(symbol)</font> with no "
    "<font face='Courier'>dimensions</font>. Everything downstream keys off "
    "<font face='Courier'>arg.dimensions</font> — <font face='Courier'>CCodeGen.get_prototype</font> emits "
    "<font face='Courier'>double x</font> instead of <font face='Courier'>double *x</font>, and the Cython "
    "wrapper declares a scalar <font face='Courier'>double x</font> parameter instead of "
    "<font face='Courier'>np.ndarray[np.double_t, ndim=2] x</font> — which is exactly the reported "
    "<font face='Courier'>TypeError: only size-1 arrays can be converted to Python scalars</font>. The new "
    "branch keeps the shape: for an <font face='Courier'>IndexedBase</font> or "
    "<font face='Courier'>MatrixSymbol</font> it derives "
    "<font face='Courier'>dims = [(S.Zero, dim - 1) for dim in symbol.shape]</font> — the same convention "
    "used for arguments that do appear in the expression — and passes it as "
    "<font face='Courier'>dimensions</font>; scalar symbols are unchanged. The fix sits in the shared base "
    "<font face='Courier'>CodeGen.routine</font>, which C (C89/C99) and Fortran use directly — verified: "
    "Fortran now emits <font face='Courier'>REAL*8, intent(in), dimension(1:2, 1:1) :: x</font> instead of a "
    "scalar declaration. Julia, Octave and Rust override <font face='Courier'>routine</font> with their own "
    "redundant-argument branch and were left untouched — a minimal, single-seam change.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/utilities/codegen.py (+11/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-16792.diff (source-only, 1 file)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-16792-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Base failure reproduced before touching source: at the pristine base commit, "
    "<font face='Courier'>codegen(('test', 1.0), code_gen=CCodeGen(), header=False, empty=False, "
    "argument_sequence=(x,))</font> with <font face='Courier'>x = MatrixSymbol('x', 2, 1)</font> produced "
    "<font face='Courier'>double test(double x)</font>, while the same call with an expression that depends "
    "on x produced <font face='Courier'>double test(double *x)</font>. Local A/B with the official dataset "
    "test patch applied (pytest 7.4.4 on Python 3.9) on sympy/utilities/tests/test_codegen.py: base side 55 "
    "passed / 1 failed (F2P test_ccode_unused_array_arg) vs fixed side 56 passed / 0 failed. Test-patch "
    "change reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression A/B on the whole sympy/utilities/tests package (fix vs stashed pristine source, official test "
    "patch applied on both sides): base 562 passed / 3 failed / 39 skipped / 168 expected-fail / 1 "
    "unexpectedly-passing vs fixed 563 passed / 2 failed / 39 skipped / 168 expected-fail / 1 "
    "unexpectedly-passing. The delta is exactly the one F2P flip (test_ccode_unused_array_arg) — the sorted "
    "failure lists differ by that single line, and no other test changed state. The 2 remaining failures "
    "(test_pytest.py::test_ignore_allows_other_warnings, test_pytest.py::test_ignore_many_warnings) are "
    "pre-existing at this base commit under this environment and identical on both sides.", BODY))
story.append(Paragraph(
    "Behavior controls verified directly on the fixed tree: the reported case now yields exactly the "
    "expected <font face='Courier'>double test(double *x)</font> signature and body; a 2-D unused "
    "<font face='Courier'>MatrixSymbol('y', 2, 3)</font> becomes <font face='Courier'>double *y</font>; a "
    "scalar unused argument stays <font face='Courier'>double s</font>; a mixed sequence "
    "<font face='Courier'>(y, s, x)</font> with a used x and s yields "
    "<font face='Courier'>double t(double *y, double s, double *x)</font>; the Fortran generator now declares "
    "the unused array with <font face='Courier'>dimension(1:2, 1:1)</font>; an unused "
    "<font face='Courier'>IndexedBase</font> argument sequence still resolves (its label carries no shape, "
    "so it stays scalar — unchanged behavior, not a regression). The generated Cython wrapper was dumped for "
    "the reported scenario: base produced <font face='Courier'>def autofunc_c(double x): return "
    "autofunc(x)</font>; fixed produces "
    "<font face='Courier'>def autofunc_c(np.ndarray[np.double_t, ndim=2] x): return autofunc(&lt;double*&gt; "
    "x.data)</font> — the wrapper now matches the C signature and passes the array buffer. The end-to-end "
    "autowrap build was not executed locally (no Cython/numpy in the local venv); the official harness "
    "covers the codegen-level assertion.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku458, image swebench/sweb.eval.x86_64.sympy_1776_sympy-16792:latest)"],
    ["Verifier detail", "FAIL_TO_PASS test_ccode_unused_array_arg: success (1/1). PASS_TO_PASS: 54/54 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0. Official in-image run: 56 passed, test exit code 0."],
    ["Verifier evidence", "reports-tanim/evidence-16792/ (report.json, test_output.txt, run_instance.log, puku-agent.puku458.json, utilities_base.txt, utilities_fixed.txt)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished, and the official SWE-bench verifier reports resolved: true — the agent-produced patch "
    "resolves the benchmark instance. Limitations, disclosed honestly: (1) the separate fresh-chat Puku Agent "
    "launch with a visible model picker could not be performed from this automation session (standing "
    "deviation, recorded; solving was done by the in-session benchmarking agent); (2) the tester-supplied "
    "editor version (1.110.29) and model (Puku-ai 2.7 Auto) are recorded as supplied — displayed effort was "
    "not programmatically observable; (3) no screenshot tooling in-session, so visual evidence is absent and "
    "terminal/file evidence is used instead; (4) the end-to-end autowrap/cython build from the problem "
    "statement was not executed locally because Cython and numpy were not installed in the local venv — the "
    "generated C prototype and Cython wrapper were inspected instead, and the official harness independently "
    "confirms the codegen-level assertion; (5) the 2 pre-existing test_pytest.py failures in the local "
    "regression run are unrelated to this change and were left untouched; (6) the local environment used "
    "Python 3.9 with era-compatible pins, while the verdict itself comes from the official evaluation image, "
    "so the local and official runs are independent confirmations.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-16792 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-16792", "09786a173e7a", "Finished", "resolved: true", "21 m 32 s", "1.110.29", "Puku-ai 2.7 Auto"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
