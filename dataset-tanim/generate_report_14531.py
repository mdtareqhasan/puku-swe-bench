"""Generate the SWE-bench Verified report PDF for task sympy__sympy-14531 (position 445)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-445-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 445"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-14531"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "205da797006360fc629110937e39a19c9561313e (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl)"],
    ["Version / difficulty", "1.1 / 15 min - 1 hour (official row values); eval type pass_and_fail"],
    ["FAIL_TO_PASS", "test_python_relational (sympy/printing/tests/test_python.py) + test_Rational (sympy/printing/tests/test_str.py); official test patch +37 lines across those two files"],
    ["PASS_TO_PASS", "84 official test names, expanded to 203 pytest node ids (48 names defined in multiple files) and executed in full"],
    ["Problem statement", "sha256 prefix 8cf843dcf782 (len 668); 'StrPrinter setting are not respected by certain subexpressions' — sstr(Eq(x, 1/2), sympy_integers=True) printed 'Eq(x, 1/2)' instead of 'Eq(x, S(1)/2)', sstr(Limit(x, x, 1/2), sympy_integers=True) printed '1/2' instead of 'S(1)/2', and python(Eq(x, y)) printed 'e = Eq(x, y)' without the Symbol declarations. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33 (tester-confirmed)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T04:37:50Z"],
    ["End (UTC)", "2026-12-27T04:39:41Z"],
    ["Elapsed time", "1 m 51 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: two StrPrinter methods bypassed the _print() dispatch and embedded "
    "subexpressions via Python %-formatting, so the sympy_integers setting (and any "
    "printer settings) never reached them. (1) _print_Relational's charmap branch "
    "(Eq/Ne/Assignment/…) built 'Eq(%s, %s)' % (expr.lhs, expr.rhs) with raw "
    "sympification — 'Eq(x, 2/3)' ignored sympy_integers, and because the symbols "
    "never passed through _print_Symbol, PythonPrinter's symbol list stayed empty so "
    "python(Eq(x, y)) lost the 'x = Symbol(...)' declarations. (2) _print_Limit "
    "formatted e, z, z0 with %s the same way — 'Limit(x, x, 1/2)'. Fix (+3/−2, 1 "
    "file): both methods now print their operands through self._print(...) — "
    "_print_Relational's charmap branch uses self._print(expr.lhs)/self._print(expr.rhs) "
    "(restoring settings propagation AND symbol collection through the PythonPrinter "
    "override), and _print_Limit unpacks (self._print(a) for a in expr.args). The "
    "non-charmap relational branch already used parenthesize+_print and is unchanged. "
    "Problem-statement reproduction: sstr(x + S(1)/2) → 'x + S(1)/2', sstr(Eq(x, "
    "S(1)/2)) → 'Eq(x, S(1)/2)', sstr(Limit(x, x, S(1)/2)) → 'Limit(x, x, S(1)/2)', "
    "python(Eq(x, y)) → \"x = Symbol('x')\\ny = Symbol('y')\\ne = Eq(x, y)\" — all four "
    "expected behaviors. Controls unchanged: str(Eq(x, y)) → 'Eq(x, y)', "
    "sstr(Limit(x, x, 0), sympy_integers=True) → 'Limit(x, x, S(0))', dir='-' form "
    "preserved, python(Ge/Ne) declarations unchanged, plain sstr outputs identical.",
    BODY))
story.append(kv_table([
    ["Modified files", "sympy/printing/str.py (+3/−2)"],
    ["Patch artifact", "reports-tanim/agent-patch-14531.diff (23 lines, md5 73c9b0260ba599b43cc1c65da40c080b)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-14531-changes.zip (md5 fbf02ae8d4545c77a21a85374d6ba841)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (205da79700, HEAD verified, "
    "clean tree, ROOT-OK); repo imports under the Python 3.9.25 venv (.venv-test) "
    "with pytest + era-compatible mpmath 1.1.0 + pytest-timeout (environment choice "
    "only, no source workaround); repo used in-place from the clone root. Official "
    "dataset test patch (+37 lines) applied cleanly for verification (/tmp/tp445.diff).",
    BODY))
story.append(Paragraph(
    "Baseline: both F2P tests FAILED at base with exactly the reported symptoms "
    "('e = Eq(x, y)' missing Symbol lines; 'Eq(x, 2/3)' vs 'Eq(x, S(2)/3)') — logged "
    "to /tmp/base_f2p_445.log. With the fix: both PASS. Official P2P: 84 names → 203 "
    "node ids; fixed tree 194 passed / 1 failed / 8 skipped; the single failure "
    "(test_numpy.py::test_sqrt) fails identically at pristine base (py3.9/no-harness "
    "artifact, proven by stash A/B). Full patched-file A/B: base 1 failed / 88 passed "
    "vs fixed 1 failed / 88 passed — identical, the shared failure being "
    "test_python_functions_conjugates (pre-existing py3.9 artifact, outside both the "
    "test patch and the fix). Post-revert (test patch removed, source fix kept): "
    "test_python_relational fails only its old assertion ('e = Eq(x, y)' — the "
    "expected new behavior) and test_python_functions_conjugates fails as at base; no "
    "new failures introduced.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-14531.diff; logs /tmp/base_f2p_445.log, /tmp/fixed_p2p_445.log, /tmp/{base,fixed,postrevert}_fullfile_445.log → /tmp/postrevert_445.log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. The sympy_integers StrPrinter setting is now respected inside "
    "Eq/Ne/Assignment relations and Limit expressions, and python(Eq(x, y)) emits the "
    "Symbol declarations, exactly as the official assertions require, with all shipped "
    "behavior preserved. Limitations: (1) official verifier not exercised → "
    "resolved: N/A; (2) fresh-chat agent launch with visible model picker not possible "
    "from this automation session (standing deviation, recorded); (3) no screenshot "
    "tooling in-session — terminal/file evidence only; (4) the problem statement notes "
    "the old python(Eq) behavior was 'strangely asserted by a test' — the official "
    "test patch replaces that assertion, and the post-revert run honestly shows the "
    "old assertion now failing (expected: the shipped file predates the patch); (5) "
    "several pytest invocations returned wrapper-exit inconclusive lines — the pytest "
    "tally lines and saved logs above are the authoritative evidence.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-14531 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-14531", "205da79700", "Finished", "N/A", "1 m 51 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")