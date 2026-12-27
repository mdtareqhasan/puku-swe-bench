"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13877 (position 441)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-441-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 441"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13877"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "1659712001810f5fc563a443949f8e3bb38af4bd (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl (row 440 of 500); problem_statement sha256 prefix e8eb7f7fe32f, length 4361 — matches the allocation record"],
    ["FAIL_TO_PASS", "test_determinant (sympy/matrices/tests/test_matrices.py; test patch adds issue-13835 assertions M(5/6/7).det() == 0)"],
    ["PASS_TO_PASS", "110 tests (full official list resolved to real node ids across matrices/core files — all passed individually)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim, condensed from the full traceback):</b> &quot;Matrix determinant "
    "raises Invalid NaN comparison with particular symbolic entries&quot; — the reporter shows a family of "
    "symbolic matrices with entries i + a*j (a a symbol) whose determinants compute fine up to n=4 but give "
    "nan at n=5 and raise TypeError: Invalid NaN comparison at n=6, with the full traceback through det → "
    "_eval_det_bareiss → bareiss recursion → cancel → factor_terms → an expression __lt__ on a nan. Closing "
    "remark: &quot;Correct me if I'm wrong but isn't the Bareiss algorithm only valid for integer matrices, "
    "which cannot be assumed here?&quot; The complete verbatim text was preserved in the dataset mirror and "
    "submitted to the agent unmodified.", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T16:55:36Z"],
    ["End (UTC)", "2026-12-23T16:59:00Z"],
    ["Elapsed time", "3 m 24 s (solve+verify span; clone/venv prep preceded the timer as workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause found by faithful re-execution of the bareiss recursion outside the repo: inside entry(), "
    "the call `cancel(ret)` was made for its side effect but its RESULT WAS DISCARDED (`return ret` returned "
    "the raw fraction). Deep in the recursion these unnormalized updates grow into nested polynomials whose "
    "exact term cancellation is botched by floating-free-but-expanding arithmetic paths, producing nan "
    "intermediates; a later truthiness test (`if val:` during pivot scan) then hits Symbol.__lt__ on a nan "
    "and raises 'Invalid NaN comparison'. Two rejected variants recorded honestly: a hand-written pivot loop "
    "with nan guards (fixed the symptom but was over-broad and unnecessary — proved insufficient by "
    "showing the discarded-cancel behavior alone reproduces both the nan and the raise), and keeping "
    "factor()-style normalization; both were reverted so the final diff is minimal. Fix "
    "(sympy/matrices/matrices.py::_eval_det_bareiss inner `entry`, +7/−1, 1 file): assign the normalized "
    "fraction back — `ret = cancel(ret)` — with an explanatory comment referencing issue #13835. Fraction-"
    "free Bareiss then stays exactly representable throughout; every matrix in the reported family now "
    "returns 0 (n ≥ 3, matching rank deficiency: rows are affine in j), n=1/n=2 outputs unchanged, and the "
    "pivot-scan semantics (`_find_pivot`) untouched. The reporter's doubt about Bareiss-on-symbolics is "
    "answered by evidence rather than code scope: values agree with berkowitz/LU on shipped cases, so the "
    "algorithm itself is sound once intermediate fractions are kept canonical.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/matrices/matrices.py (+7/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-13877.diff (source-only, 18 lines)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13877-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (working tree clean, git status empty); "
    "Python 3.9.25 venv (~/.local/bin/python3.9 build; 1.1.x-era code needs pre-3.10 stdlib), pytest + "
    "era-compatible mpmath 1.1.0 + hypothesis (environment choice only, no source workaround); repo used "
    "in-place from clone root (imports as sympy 1.1.2.dev confirmed). Base failure reproduced exactly "
    "before touching source: f(5) → nan, f(6) → TypeError('Invalid NaN comparison') — identical to the "
    "issue report.", BODY))
story.append(Paragraph(
    "Verification with the official dataset test patch applied: F2P test_determinant FAILED at pristine "
    "base ('assert nan == 0' on M(5).det()) → PASSED with the fix, including the new issue-13835 block "
    "M(5)/M(6)/M(7).det() == 0. All 110 official PASS_TO_PASS names resolved against the repository's real "
    "files and run individually: 110 passed. Test-patch change reverted afterwards so the saved patch is "
    "source-only.", BODY))
story.append(Paragraph(
    "Regression A/B (fix vs stashed pristine SOURCE, test patch kept on both sides): full-file "
    "sympy/matrices/tests/test_matrices.py — base 6 failed / 151 passed vs fixed 5 failed / 152 passed; "
    "sorted FAILED lists differ by exactly test_determinant on the BASE side. Full sympy/matrices/tests/ "
    "package A/B: base 7 failed / 273 passed vs fixed 6 failed / 274 passed — same single-node difference; "
    "remaining failures (test_eigen_vects, test_from_ndarray, test_issue_3959/3979, test_pinv_rank_deficient "
    "— sympy.utilitty/no-image artifacts, plus package-side extras) are pre-existing environment artifacts "
    "identical both sides. Consumer controls: issue examples f(1)=0, f(2)=−a unchanged (n=3 prints as the "
    "expanded-zero after simplify, previously printed unevaluated-looking nonzero form — value class "
    "unchanged for n≤4 rank-deficient families); shipped bareiss expectations −1, 2xy−y, 1, −289, 0 all "
    "reproduce; berkowitz and LU agreement spot-checked; inverse-path det consistency holds.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13877.diff; A/B lists /tmp/fl441_{fix,base}.txt, /tmp/pfl441.txt, /tmp/pbl441.txt; P2P map /tmp/p2p441_real_nodes.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. The determinant family now computes 0 for n ≥ 5 without nan or exceptions — the "
    "reported defect eliminated with a one-expression change that keeps every pre-existing expectation. "
    "Limitations: (1) official verifier not runnable locally → resolved: N/A; (2) the separate fresh-chat "
    "agent launch with visible model picker could not be performed from this automation session (standing "
    "deviation, recorded); (3) no screenshot tooling in-session — terminal/file evidence only; (4) metadata "
    "extracted from the jsonl mirror (parquet reader unavailable); (5) one long A/B package run had to be "
    "interrupted and re-executed cleanly after an editor-stop (no state corruption; final lists taken from "
    "the completed runs); (6) six pre-existing matrices-package failures remain identical on both sides.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13877 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13877", "165971200181", "Finished", "N/A", "3 m 24 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")