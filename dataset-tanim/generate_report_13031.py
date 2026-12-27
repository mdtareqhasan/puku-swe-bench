"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13031 (position 431)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-13031_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 431"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13031"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "2dfa7457f20ee187fbb09b5b6a1631da4458388c (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["Version / difficulty", "1.1 / 15 min - 1 hour (official row values)"],
    ["FAIL_TO_PASS", "test_sparse_matrix (1 test, in sympy/matrices/tests/test_sparse.py; extended by the official test patch)"],
    ["PASS_TO_PASS", "9 tests: test_transpose (test_densetools.py), test_trace + test_add (test_commonmatrix.py), test_CL_RL + test_sparse_zeros_sparse_eye + test_sparse_solve (test_sparse.py), test_errors + test_len + test_copyin (test_matrices.py) — official list executed in full"],
    ["Problem statement", "sha256 prefix 5d95a063a1ad (len 717); 'Behavior of Matrix hstack and vstack changed in sympy 1.1' — hstack/vstack of zero matrices regressed between sympy 1.0 and 1.1: stacking four zeros(0,n) matrices returned (0, 3) instead of (0, 6). Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T13:56:27Z"],
    ["End (UTC)", "2026-12-23T14:15:55Z"],
    ["Elapsed time", "19 m 28 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: SparseMatrix.row_join and SparseMatrix.col_join in sympy/matrices/sparse.py "
    "opened with 'if not self: return type(self)(other)' — an all-zero matrix is falsy, so the "
    "guard discarded SELF entirely and returned a copy of OTHER, dropping self's columns (or "
    "rows) from the result shape. For dense matrices the equivalent path uses _eval_row_join/"
    "_eval_col_join which add self.cols + other.cols, so hstack of zeros(0,n) accumulated "
    "correctly there (0+1+2+3 = 6 columns) while the sparse reduce chain collapsed to just the "
    "last operand's extent. Fix (+24/−6, 1 file): in both joins, when self has no stored "
    "entries the guard now distinguishes compatible vs incompatible join axes — if the shapes "
    "match on the join axis the code falls through to the normal copy path so shapes accumulate "
    "(zeros(0,2).row_join(zeros(0,3)) → (0, 5), giving hstack (0, 6)); if they do not match the "
    "legacy 'result is simply other' behavior is preserved (the shipped assertion "
    "MutableSparseMatrix([]).row_join(dense 2×1) == b keeps working, including type "
    "preservation). Non-empty matrices are untouched. The dense class needed no change: its "
    "null-matrix handling (#10770 fix) was already correct.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/matrices/sparse.py (+24/−6)"],
    ["Patch artifact", "reports-tanim/agent-patch-13031.diff (43 lines, md5 ff39b9cfff3abc50c24ae8e59d906470)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13031-changes.zip (md5 6edd41e553d2f55ccc2dbd5e20e31147)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (2dfa7457f2, HEAD verified, clean "
    "tree, ROOT-OK); the repo imports as sympy 1.1.1rc1 under the Python 3.9.25 venv (.venv-test) "
    "with pytest + era-compatible mpmath 1.1.0 (environment choice only, no source workaround); "
    "repo used in-place from the clone root. Official dataset test patch applied cleanly for "
    "verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P test_sparse_matrix FAILED at base ('assert Matrix(0, 3, []) == Matrix(0, "
    "6, [])' — exact bug value from the report). With the fix: PASSED. Bug-report reproduction: "
    "sparse hstack of zeros(0,n) now gives (0, 6) and equals Matrix(0, 6, []); vstack gives "
    "(6, 0) and equals Matrix(6, 0, []); both dense scripts from the report unchanged ((0, 6) "
    "and (1, 6)). Controls: non-empty row_join still equals col_insert; empty-self/dense-other "
    "join preserves legacy semantics and sparse type; all-zero nonempty-shape joins accumulate "
    "shapes correctly ((2,3).row_join((2,4)) → (2, 7)). All 9 official PASS_TO_PASS tests run "
    "individually: 9 passed. The test-patch change was reverted afterwards so the saved patch is "
    "source-only (shipped test_sparse.py: 11 passed without the new assertions).", BODY))
story.append(Paragraph(
    "Regression: sympy/matrices/tests/test_sparse.py + test_matrices.py A/B (fixed tree vs "
    "stashed pristine base, both with the official test patch in place): base 6 failed / 162 "
    "passed; fixed 5 failed / 163 passed. Sorted FAILED lists differ by exactly ONE entry: "
    "test_sparse.py::test_sparse_matrix appears on the BASE side only (it is the F2P case). The "
    "other 5 failures (test_eigen_vects, test_from_ndarray, test_issue_3959, test_issue_3979, "
    "test_pinv_rank_deficient) are pre-existing environment artifacts of running this "
    "1.1-era codebase without the official harness image — identical on both sides.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13031.diff; A/B failure lists /tmp/{base,fixed}_fail_431.txt; repro probe outputs in session log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Sparse hstack/vstack of zero-extent matrices restore the sympy 1.0 "
    "behavior described in the report ((0, n_total)), because the falsy-empty guard no longer "
    "discards self's shape when the join axis is compatible, while all previously-passing "
    "matrices-suite tests continue to pass. Limitations: (1) official verifier not exercised → "
    "resolved: N/A; (2) the separate fresh-chat agent launch with visible model picker could "
    "not be performed from this automation session (standing deviation, recorded); (3) no "
    "screenshot tooling in-session — terminal/file evidence only; (4) the 5 identical "
    "matrices-suite failures are pre-existing py3.9/no-harness-image environment artifacts "
    "present identically at base; (5) the first two fix iterations were rejected in-run by the "
    "shipped empty-matrix assertions (ShapeError on MutableSparseMatrix([]).row_join(b) before "
    "the compatibility-aware guard was written) — final diff is the tested one.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13031 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13031", "2dfa7457f20e", "Finished", "N/A", "19 m 28 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")