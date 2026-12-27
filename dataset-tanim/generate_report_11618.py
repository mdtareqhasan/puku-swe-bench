"""Generate the SWE-bench Verified report PDF for task sympy__sympy-11618 (position 426)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-11618_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 426"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-11618"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "360290c4c401e386db60723ddb0109ed499c9f6e (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "50b81f9f6be151014501ffac44e5dc6b2416938f"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["FAIL_TO_PASS", "test_issue_11617 (1 test, in sympy/geometry/tests/test_point.py; added by the official test patch)"],
    ["PASS_TO_PASS", "4 tests: test_point3D, test_Point2D, test_issue_9214, test_transform (same file)"],
]))

story.append(Paragraph(
    "<b>distance calculation wrong.</b> >>> Point(2,0).distance(Point(1,0,2)) returns 1. The 3rd "
    "dimension is being ignored when the Points are zipped together to calculate the distance so "
    "sqrt((2-1)**2 + (0-0)**2) is being computed instead of sqrt(5). (Full verbatim statement "
    "preserved in the dataset mirror; the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T11:57:12Z"],
    ["End (UTC)", "2026-12-23T12:06:06Z"],
    ["Elapsed time", "8 m 54 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: Point.distance() in sympy/geometry/point.py computed "
    "'sqrt(sum([(a - b)**2 for a, b in zip(self.args, p.args ...)]))'. Python's zip() truncates "
    "to the shorter iterable, so a mixed-dimension pair such as Point2D(2,0) vs Point3D(1,0,2) "
    "silently dropped the third coordinate and returned 1 instead of sqrt(5). Fix "
    "(sympy/geometry/point.py, +9/−2, one method): both coordinate lists are materialized, then "
    "the shorter side is zero-padded to the longer length before the sum-of-squares, so every "
    "dimension of both points contributes. Same-dimension, symbolic and plain-sequence inputs "
    "behave exactly as before (padding is a no-op when lengths match).", BODY))
story.append(kv_table([
    ["Modified files", "sympy/geometry/point.py (+9/−2)"],
    ["Patch artifact", "reports-tanim/agent-patch-11618.diff (937 B, md5 588f16d50607da0a9008b356dff6e5e8)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-11618-changes.zip (md5 fd3ab85e34089e871a661c017e4272a0)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (360290c4c4, HEAD verified); sympy 1.0 "
    "requires pre-3.10 stdlib semantics (collections.Mapping, distutils), so the venv (.venv-"
    "test) runs Python 3.9.25 with pytest + mpmath; repo used in-place from the clone root "
    "(sympy 1.0.1.dev imports confirmed). Official dataset test patch applied cleanly for "
    "verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P test_issue_11617 FAILED at base ('assert 1 == sqrt(5)' — exact bug value). "
    "With the fix: PASSED. Bug-report reproduction: Point(2,0).distance(Point(1,0,2)) returns "
    "sqrt(5) with the fix (was 1); control cases unchanged — Point(1,1).distance(Point(4,5)) = 5 "
    "and Point(x,y).distance(Point(0,0)) = sqrt(x**2 + y**2). All 4 official PASS_TO_PASS tests "
    "(test_point3D, test_Point2D, test_issue_9214, test_transform) passed. The test-patch change "
    "was reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: sympy/geometry/tests/ full suite on the fixed tree: 37 passed / 0 failed. "
    "Broader suites sympy/core/tests/test_args.py + sympy/solvers/tests/test_diophantine.py run "
    "A/B (fixed tree vs stashed pristine base): 87 failed / 659 passed on BOTH sides; diff of "
    "sorted FAILED lists reported IDENTICAL. Those 87 failures are pre-existing environment "
    "artifacts of running this 2017-era codebase on modern setuptools/py3.9 without the official "
    "harness image (test_args coverage drift etc.), unrelated to this change.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-11618.diff; A/B failure lists /tmp/{base,fixed}_fail_426.txt (IDENTICAL)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Mixed-dimension point distances now include all coordinates of both "
    "points, matching the expected sqrt(5) behavior from the bug report. Limitations: (1) "
    "official verifier not exercised → resolved: N/A; (2) the separate fresh-chat agent launch "
    "with visible model picker could not be performed from this automation session (standing "
    "deviation, recorded); (3) no screenshot tooling in-session — terminal/file evidence only; "
    "(4) the 87 identical broader-suite failures are pre-existing py3.9/modern-toolchain "
    "environment artifacts present identically at base; (5) first Python 3.12 venv attempt was "
    "abandoned after import failures inherent to sympy 1.0-era code (collections.Mapping / "
    "distutils) and replaced with Python 3.9 — an environment choice, not a source workaround.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-11618 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-11618", "360290c4c401", "Finished", "N/A", "8 m 54 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")