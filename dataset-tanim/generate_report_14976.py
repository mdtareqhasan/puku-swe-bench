"""Generate the SWE-bench Verified report PDF for task sympy__sympy-14976 (position 447)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-447-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 447"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-14976"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "9cbea134220b0b951587e11b63e2c832c7246cbc (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl)"],
    ["Version / difficulty", "1.2 / 15 min - 1 hour (official row values); eval type pass_to_pass"],
    ["FAIL_TO_PASS", "test_MpmathPrinter (sympy/printing/tests/test_pycode.py); official test patch +39 lines also adds Rational to imports and a new test_nsolve_rational in sympy/solvers/tests/test_numeric.py"],
    ["PASS_TO_PASS", "13 official tests across test_pycode.py / test_codegen.py / test_numeric.py; all executed individually"],
    ["Problem statement", "sha256 prefix 3c0d98bb2098 (len 680); lambdify(modules='mpmath') does not wrap rationals — Rational literals inside an mpmath-lambdified function stay as Python rationals (e.g. 'RisingFactorial(18, x) - 232/3'), truncating nsolve precision. Full verbatim statement submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33 (tester-confirmed)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T04:56:22Z"],
    ["End (UTC)", "2026-12-27T04:57:13Z"],
    ["Elapsed time", "51 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: MpmathPrinter (sympy/printing/pycode.py) inherits Integer/Rational "
    "printing straight from PythonCodePrinter, so exact numbers were emitted as bare "
    "Python literals ('232/3', '2'). Python's arbitrary-precision rationals defeat "
    "mpmath's working precision: inside an nsolve iteration the rational forces float "
    "truncation (the reported rf(18,x0) residual ended at ...0941925048828125 after "
    "exactly 64 significant digits). Fix (+8/−0, 1 file): MpmathPrinter now overrides "
    "_print_Rational to emit mpmath.mpf(p)/mpmath.mpf(q) and _print_Integer to emit "
    "mpmath.mpf(int(e)), so every literal entering the lambdified function is built "
    "through mpmath at the caller's working precision. Floats keep their existing "
    "mpf tuple form. All other printers (numpy/scipy/python/js codegen) are "
    "deliberately untouched. Problem-statement reproduction after fix: the "
    "mpmath-lambdified rf equation wraps 232/3 as mpf division and nsolve(..., prec=64) "
    "now leaves residual ~1.2e-63 vs the previously reported truncated value.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/printing/pycode.py (+8/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-14976.diff (19 lines, md5 eb9b9e85d2fc34f07a91a07d99120eb2)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-14976-changes.zip (md5 3e5765b6deed666cd41c58a01d6fdb5c)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (9cbea13422, HEAD verified, "
    "clean tree, ROOT-OK); repo imports under the Python 3.9.25 venv (.venv-test) "
    "with pytest + era-compatible mpmath 1.1.0 + pytest-timeout (environment choice "
    "only, no source workaround); repo used in-place from the clone root. Official "
    "dataset test patch (+39 lines) applied cleanly for verification (/tmp/tp447.diff).",
    BODY))
story.append(Paragraph(
    "Baseline: both F2P nodes FAILED at pristine base with the test patch — "
    "test_MpmathPrinter (missing mpf wrapping assertion) and test_nsolve_rational "
    "(assert 0.3... mismatch) — logged to /tmp/base_f2p_447.log. With the fix: both "
    "PASSED. All 13 official PASS_TO_PASS tests resolved to real node ids and run "
    "individually: 3 passed (batch 1: test_PythonCodePrinter, test_NumPyPrinter, "
    "test_SciPyPrinter) + 10 passed (batch 2: reserved_words, printmethod, "
    "codegen_ast_nodes, and the 7 nsolve-family tests in test_numeric.py) — zero "
    "failures. Regression A/B (fix vs stashed pristine SOURCE, test patch both sides) "
    "over the two touched files: base 4 failed / 14 passed (the 2 F2P nodes plus "
    "pre-existing test_issue_6408_fail and test_nsolve_fail) vs fixed 2 failed / 16 "
    "passed — sorted FAILED lists differ by exactly the two F2P flips on the BASE "
    "side; the 2 remaining failures fail identically on the fully pristine tree "
    "(expected-failure probes raising ValueError, pre-existing artifacts). Post-revert "
    "(test patch removed, source fix kept): full test_pycode.py 8 passed / exit 0 "
    "(/tmp/postrevert_447.log). No regressions introduced.",
    BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "logs /tmp/base_f2p_447.log, /tmp/fixed_f2p_447.log, /tmp/p2p_a_447.log, /tmp/p2p_b_447.log, /tmp/{base,fixed}_fullfile_447.log, /tmp/postrevert_447.log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. mpmath lambdification now wraps exact integers and rationals "
    "as mpf operations, restoring full working-precision behaviour through nsolve "
    "(residual shrank from the reported truncation to ~1e-63 at prec=64), with all "
    "official F2P and P2P nodes green. Limitations: (1) official verifier not "
    "exercised → resolved: N/A; (2) fresh-chat agent launch with visible model picker "
    "not possible from this automation session (standing deviation, recorded); (3) no "
    "screenshot tooling in-session — terminal/file evidence only; (4) several pytest "
    "invocations returned wrapper-exit inconclusive lines — the pytest tally lines "
    "(exit 0 runs) and saved logs above are the authoritative evidence.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-14976 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-14976", "9cbea13422", "Finished", "N/A", "51 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")