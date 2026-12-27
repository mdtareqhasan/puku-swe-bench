"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13372 (position 433)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-13372_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 433"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13372"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "30379ea6e225e37833a764ac2da7b7fadf5fe374 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["Version / difficulty", "1.1 / <15 min fix (official row values); eval type pass_and_fail"],
    ["FAIL_TO_PASS", "test_evalf_bugs (sympy/core/tests/test_evalf.py) — extended by the official test patch (+2 lines, issue-13076 case)"],
    ["PASS_TO_PASS", "44 tests across sympy/core/tests (names resolved to 49 pytest node ids incl. multi-file names); official list executed in full"],
    ["Problem statement", "sha256 prefix fea79ea0704f (len 1183); 'UnboundLocalError in evalf' — Mul(Max(0, y), x, evaluate=False).evalf() crashed with KeyError: Max chained into UnboundLocalError ('reprec' referenced before assignment) in sympy/core/evalf.py's fallback path. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T15:00:17Z"],
    ["End (UTC)", "2026-12-23T15:02:10Z"],
    ["Elapsed time", "1 m 53 s (timer started at environment readiness; clone/environment prep counted separately as workflow step 2)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: in sympy/core/evalf.py's evalf() function, when a class is absent "
    "from evalf_table (KeyError: Max for unevaluated Mul(..., Max(0,y))) the fallback "
    "path computes re/im via _to_mpmath. For an expression that never reduces to a "
    "number, as_real_imag() yields symbolic parts whose .is_number is False and which "
    "are not == 0, so neither branch assigns reprec/imprec — execution then fell "
    "through to 'r = re, im, reprec, imprec' with undefined locals → UnboundLocalError. "
    "Fix (+15/−0, 1 file): both the real-part chain and the imaginary-part chain now "
    "raise NotImplementedError explicitly when the part did not reduce to a number "
    "(mirroring the existing re==0 / im==0 handling), and the surrounding try block "
    "gains 'except NotImplementedError: raise' so the signal propagates cleanly to "
    "callers instead of leaking undefined locals into the result tuple. evalf callers "
    "then fall back to returning the original unevaluated expression. First iteration "
    "only guarded the im-chain and crashed one frame earlier on reprec; the final diff "
    "guards both chains.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/core/evalf.py (+15/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-13372.diff (35 lines, md5 e762bac452e3c433268f7ef965c9dce4)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13372-changes.zip (md5 9d6eed784954218709f87ba489eb59df)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (30379ea6e2, HEAD verified, clean "
    "tree, ROOT-OK); repo imports as sympy 1.1.2.dev under the Python 3.9.25 venv (.venv-test) "
    "with pytest + era-compatible mpmath 1.1.0 (environment choice only, no source workaround); "
    "repo used in-place from the clone root. Official dataset test patch (+2 lines) applied "
    "cleanly for verification (/tmp/tp433.diff).", BODY))
story.append(Paragraph(
    "Baseline: F2P test_evalf_bugs FAILED at base with exactly the reported error chain "
    "(KeyError: Max → UnboundLocalError: local variable 'reprec' referenced before "
    "assignment). With the fix: PASSED. Bug-report reproduction: both problem-statement "
    "orders Mul(x, Max(0,y)).evalf() and Mul(Max(0,y), x).evalf() now return x*Max(0, y). "
    "Controls unchanged: pi*x and Float(2.5)*x still evaluate numerically; integrate(sin,"
    "(0,pi)) → 2.000…; zoo.evalf() stays zoo; (Max(0,y)+1).evalf() → Max(0,y)+1.0; subs={y:3} "
    "variant works. All 44 official PASS_TO_PASS (49 node ids): fixed tree 48 passed / "
    "1 failed; pristine base identical — the single failure test_sympify.py::"
    "test_evaluate_false (ValueError: NaN…) was proven to fail at pristine base by stash-"
    "bisect (pre-existing py3.9/no-harness-image artifact, P2P FAILED lists IDENTICAL).", BODY))
story.append(Paragraph(
    "Regression: full sympy/core/tests/test_evalf.py A/B without the test patch on both "
    "sides: base 2 failed / 46 passed vs fixed 2 failed / 46 passed — same two failures "
    "(test_evalf_complex_bug, test_evalf_complex_powers_bug), pre-existing py3.9/mpmath-"
    "era artifacts identical at base. Test-patch change reverted afterwards so the saved "
    "patch is source-only.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13372.diff; logs /tmp/{base,fixed}_{f2p,p2p,evalf}_433.log; P2P A/B FAILED lists identical"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Unevaluated Muls containing non-numerically-evaluating functions "
    "like Max now return the expression unevaluated from .evalf() instead of crashing "
    "with UnboundLocalError, while every previously-passing behavior is preserved (identical "
    "P2P and evalf-suite results base vs fixed). Limitations: (1) official verifier not "
    "exercised → resolved: N/A; (2) the separate fresh-chat agent launch with visible model "
    "picker could not be performed from this automation session (standing deviation, "
    "recorded); (3) no screenshot tooling in-session — terminal/file evidence only; (4) the "
    "identical P2P/evalf-suite failures are pre-existing py3.9/no-harness-image artifacts; "
    "(5) the elapsed window measures the solve+verify span after environment readiness "
    "(clone and venv build ran before the timer, documented as workspace preparation); (6) "
    "one mid-run iteration guarded only the imaginary chain and crashed on reprec one frame "
    "earlier — corrected in-run; final diff is the tested one.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13372 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13372", "30379ea6e2", "Finished", "N/A", "1 m 53 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")