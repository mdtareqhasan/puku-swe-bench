"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13757 (position 438)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-438-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 438"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13757"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "a5e6a101869e027e7930e694f8b1cfb082603453 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl (row 437 of 500); problem_statement sha256 prefix 63fe3a94f352, length 421 — matches the allocation record"],
    ["FAIL_TO_PASS", "test_issue_13079 (sympy/polys/tests/test_polytools.py, added by the official test patch)"],
    ["PASS_TO_PASS", "166 tests (official list executed at their real locations across 12 files — full official list)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;Multiplying an expression by a Poly does not "
    "evaluate when the expression is on the left side of the multiplication.&quot; Tested in Python "
    "3.4/3.6 64-bit, version 1.1.2.dev0. Evidence given: <b>Poly(x)*x</b> → Poly(x**2, x, domain='ZZ') "
    "but <b>x*Poly(x)</b> → x*Poly(x, x, domain='ZZ') (unevaluated Mul); <b>-2*Poly(x)</b> → "
    "Poly(-2*x, ...) works, but <b>S(-2)*Poly(x)</b> → -2*Poly(x, x, domain='ZZ') (unevaluated) while "
    "Poly(x)*S(-2) evaluates. The complete verbatim text was preserved in the dataset mirror and "
    "submitted to the agent unmodified.", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T16:04:20Z"],
    ["End (UTC)", "2026-12-23T16:10:46Z"],
    ["Elapsed time", "6 m 26 s (solve+verify span; clone/venv prep preceded the timer as workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause analysis: SymPy dispatches binary operators via _op_priority — Expr subclasses whose "
    "operand has a higher priority defer handling to it through call_highest_priority wrappers on the "
    "Expr dunders. Poly defines its own __mul__/__rmul__/__add__ etc. that fold convertibles into a "
    "Poly, but inherited Expr._op_priority = 10.0, equal to every other operand, so the strict '>' "
    "comparison never routed anything through Poly's methods: Symbol.__mul__ built an unevaluated "
    "Mul(x, Poly) before Python ever tried the reflected method (only plain int operands accidentally "
    "worked, because int.__mul__ returns NotImplemented and the interpreter then calls "
    "Poly.__rmul__). Fix (sympy/polys/polytools.py, +6/−0, 1 file): set class attribute "
    "_op_priority = 10.1 on Poly with an explanatory comment. Any Expr operand now defers to Poly's "
    "own arithmetic protocol, so products/sums with Poly operands fold exactly as the existing dunder "
    "methods already implement (convertible g → Poly(g,*gens); non-convertible like sin(x) → expr-level "
    "fallback preserved by those same methods). No logic lines changed.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/polys/polytools.py (+6/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-13757.diff (source-only)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13757-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (working tree clean, git status empty); "
    "Python 3.9.25 venv (uv-managed CPython; 1.1.x-era code needs pre-3.10 stdlib), pytest + "
    "era-compatible mpmath 1.1.0 + hypothesis (environment choice only, no source workaround); repo "
    "used in-place from clone root (imports as sympy 1.1.2.dev confirmed). All issue scenarios "
    "reproduced at base first: x*Poly(x) → unevaluated Mul; S(-2)*Poly(x) → unevaluated Mul; "
    "(I*Poly(x)).match(I*p) → {p_: Poly(x)} under the old expectation.", BODY))
story.append(Paragraph(
    "Verification with the official dataset test patch applied (test_patch_13757.diff: adds "
    "test_issue_13079 and updates the match assertion to {p: x}): F2P test_issue_13079 FAILED at "
    "pristine base (AssertionError) → PASSED with the fix; updated test_match.py::test_mul also PASSES "
    "((I*Poly(x)) now folds to Poly(I*x, x, EX) whose wild-pattern match yields {p_: x} — the exact "
    "new expectation). Note: the dataset lists bare test names without file paths; all 166 P2P names "
    "were located in their actual files (12 files incl. test_polytools, test_match, test_expr, "
    "test_priority, ... and run individually: 166 passed. Test-patch change reverted afterwards so the "
    "saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression A/B (fix vs stashed pristine base, both with the test patch): four-suite run "
    "(test_priority + test_polytools + test_match + test_expr) 7 failed / 273 passed both sides — sorted "
    "FAILED lists IDENTICAL (all pre-existing xfail-style/env artifacts: test_call_2, test_float_0_fail, "
    "test_functions_X1, test_issue_4883, test_factor_noeval, test_issue_5786, "
    "test_poly_matching_consistency). Full sympy/polys/tests/ directory A/B: 5 failed / 774 passed with "
    "fix vs 5 failed / 773 passed at base (base lacks the new F2P test) — FAILED sets IDENTICAL "
    "(same five pre-existing failures). Direct behavioral sweep verified correct folding for Integer, "
    "Float, Rational, sqrt2/EX-domain coercion, I, (x+y), and unchanged fallbacks for sin/exp operands; "
    "P + x, x − P, P**2, cross-gen Poly(x)+Poly(y) all behave as documented Poly algebra.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13757.diff; A/B lists /tmp/f438_{fix,base}.txt and /tmp/pmx_{fix,base}.txt; P2P node map /tmp/p2p_real_nodes.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Left-side (and generally any-Expr) multiplication/addition with a Poly now "
    "evaluates through Poly's own arithmetic protocol instead of building an unevaluated Mul/Add, "
    "exactly matching the issue's expected outputs. Limitations: (1) official verifier not runnable "
    "locally → resolved: N/A; (2) the separate fresh-chat agent launch with visible model picker could "
    "not be performed from this automation session (standing deviation, recorded); (3) no screenshot "
    "tooling in-session — terminal/file evidence only; (4) metadata extracted from the jsonl mirror "
    "(parquet reader unavailable); (5) dataset P2P entries carry bare test names — resolved against "
    "the repository's actual file layout rather than guessed paths; (6) seven pre-existing failures "
    "remain identical on both sides of the regression A/B.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13757 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13757", "a5e6a101869e", "Finished", "N/A", "6 m 26 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")