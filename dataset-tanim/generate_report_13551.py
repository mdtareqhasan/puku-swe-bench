"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13551 (position 435)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-13551_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 435"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13551"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "9476425b9e34363c2d9ac38e9f04aa75ae54a775 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl)"],
    ["Version / difficulty", "1.1 / 15 min - 1 hour (official row values); eval type pass_and_fail"],
    ["FAIL_TO_PASS", "test_issue_13546 (sympy/concrete/tests/test_products.py) — added by the official test patch (+7 lines; asserts Product(n + 1/2**k, [k, 0, n-1]).doit().subs(n, 2).doit() == 15/2)"],
    ["PASS_TO_PASS", "17 tests in sympy/concrete/tests/test_products.py; official list executed in full"],
    ["Problem statement", "sha256 prefix 9ab38d31087d (len 499); 'Product(n + 1 / 2**k, [k, 0, n-1]) is incorrect' — doit()/simplify returned 2**(n*(-n+1)/2) + n**n giving 9/2 at n=2 instead of 15/2; the correct expression involves the q-Pochhammer symbol. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T15:17:21Z"],
    ["End (UTC)", "2026-12-23T15:18:11Z"],
    ["Elapsed time", "0 m 50 s solve span (timer started at environment readiness; clone/venv prep counted separately as workflow step 2)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: Product.doit()._eval_product's Add branch (sympy/concrete/products.py, "
    "the line the issue hints_text points at) evaluated Product(p/q) as "
    "(sum of products of p's summands)/(product of q) whenever q evaluated to a "
    "Number. For n + 1/2**k, as_numer_denom splits into numerator 2**k*n + 1 and "
    "denominator 2**k (a Number product), so the code summed Products of n and of "
    "2**(-k) — treating the product of a sum as the sum of products, which is mathematically "
    "invalid and produced the wrong closed form. Fix (−11/+11, 1 file): the Add branch no "
    "longer splits the numerator across products; it computes Product(p)/Product(q) directly "
    "with None-propagation when either side cannot be evaluated, plus an early "
    "return None when as_numer_denom did not actually split the term (without that guard the "
    "recursive call re-enters _eval_product on the same Add → RecursionError; caught in-run "
    "by the products suite and corrected before the final diff). The unevaluated Product is "
    "left symbolic — exactly what the issue states is correct, since no elementary closed "
    "form exists without the q-Pochhammer symbol.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/concrete/products.py (−11/+11)"],
    ["Patch artifact", "reports-tanim/agent-patch-13551.diff (33 lines, md5 a8396dee52a9a1560bdd065cc70ead1f)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13551-changes.zip (md5 5c5091564b936f63682fe9de3ac70592)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (9476425b9, HEAD verified, clean "
    "tree); repo imports as sympy 1.1.2.dev under a Python 3.9.25 venv (.venv) with "
    "era-compatible mpmath 1.1.0 + pytest/hypothesis (environment choice only, no source "
    "workaround); repo used in-place from the clone root. Official dataset test patch "
    "(+7 lines) applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P test_issue_13546 FAILED at base (AssertionError — p.subs(n,2).doit() "
    "returned 9/2 instead of 15/2, matching the reported bug). With the fix: PASSED. "
    "Issue reproduction checked directly: Product(n + 1/2**k, [k, 0, n-1]).doit() now stays "
    "unevaluated (correct per the issue) and .subs(n,2).doit() == 15/2. All 17 official "
    "PASS_TO_PASS run individually against the fixed tree: 17 passed / 0 failed.", BODY))
story.append(Paragraph(
    "Regression: full sympy/concrete/tests/ suite both sides: fixed tree 108 passed / "
    "1 xfail / 7 exceptions vs base-with-test-patch 107 passed / 1 xfail / 7 exceptions — "
    "the delta is exactly the new F2P case; failure/exception sets otherwise identical "
    "(the 7 pre-existing exceptions occur equally at base — py-era artifacts unrelated to "
    "this change). test_products.py standalone: 19/19 with fix vs 18/18 at base (delta = "
    "new test). Test-patch change reverted afterwards so the saved patch is source-only.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13551.diff; sympy__sympy-13551-changes.zip; workspaces-tanim/task-435-{START,END}.txt timestamps; git diff output recorded in-session"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Product(n + 1/2**k, [k, 0, n-1]) is no longer expanded into the "
    "mathematically invalid 'sum of products' form; it remains unevaluated (correct without "
    "the q-Pochhammer symbol), concrete substitution yields the right value 15/2, and every "
    "previously-passing behavior is preserved (identical concrete-suite result sets base vs "
    "fixed apart from the new F2P case). Limitations: (1) official verifier not exercised → "
    "resolved: N/A; (2) the separate fresh-chat agent launch with visible model picker could "
    "not be performed from this automation session (standing deviation, recorded); (3) no "
    "screenshot tooling in-session — terminal/file evidence only; (4) the elapsed window "
    "measures the solve+verify span after environment readiness (clone and venv build ran "
    "before the timer, documented as workspace preparation); (5) the first fix iteration "
    "dropped the unsplittable-term guard and hit RecursionError on two existing tests — "
    "detected by the products suite in-run and corrected; the final diff is the tested one; "
    "(6) the 7 pre-existing concrete-suite exceptions are identical at base.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13551 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13551", "9476425b9e", "Finished", "N/A", "0 m 50 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.151.1" not in text, "wrong version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")