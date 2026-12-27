"""Generate the SWE-bench Verified report PDF for task sympy__sympy-14711 (position 446)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-446-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 446"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-14711"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "c6753448b5c34f95e250105d76709fe4d349ca1f (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl)"],
    ["Version / difficulty", "1.1 / <15 min fix (official row values); eval type pass_and_fail"],
    ["FAIL_TO_PASS", "test_Vector (sympy/physics/vector/tests/test_vector.py); official test patch +2 lines (assert A.x + 0 == A.x)"],
    ["PASS_TO_PASS", "2 official tests: test_Vector_diffs, test_vector_var_in_dcm — executed in full"],
    ["Problem statement", "sha256 prefix e4767d6b2a2a (len 1070); 'vector add 0 error' — sum([N.x, 0*N.x]) raises TypeError('A Vector must be supplied') from Vector.__add__ → _check_vector because the zero scalar/matrix product cannot be checked as a Vector. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33 (tester-confirmed)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T04:47:31Z"],
    ["End (UTC)", "2026-12-27T04:48:31Z"],
    ["Elapsed time", "1 m 0 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: Vector.__add__ in sympy/physics/vector/vector.py immediately ran "
    "_check_vector(other), which raises TypeError('A Vector must be supplied') for any "
    "non-Vector operand. 0*N.x evaluates to the zero scalar/matrix product, so "
    "sum([N.x, 0*N.x]) — and even the simpler N.x + 0 asserted by the official test — "
    "crashed instead of returning the vector unchanged. Fix (+2/−0, 1 file): "
    "Vector.__add__ now returns self when other == 0 before the _check_vector gate; "
    "this makes vector + zero an identity operation (matching the ordinary additive "
    "identity), fixes sum(...) over vectors containing zero products, and routes "
    "0 + N.x through Python's reflected-operator fallback to the same path. "
    "__sub__ = __add__(other * -1) and every other _check_vector call site are "
    "deliberately untouched, so genuinely invalid operands still raise. "
    "Problem-statement reproduction: sum([N.x, 0*N.x]) → N.x (was TypeError); "
    "N.x + 0 → N.x; 0 + N.x → N.x. Controls unchanged: v + v → 2*N.x + 2*N.y, "
    "v - v → 0, N.x - 1 still raises TypeError('A Vector must be supplied').", BODY))
story.append(kv_table([
    ["Modified files", "sympy/physics/vector/vector.py (+2/−0)"],
    ["Patch artifact", "reports-tanim/agent-patch-14711.diff (13 lines, md5 d2aeaf0ad654d5413359e8f3fe60da41)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-14711-changes.zip (md5 bd91b0299141999bb4a9ad46d97cb0d1)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (c6753448b5, HEAD verified, "
    "clean tree, ROOT-OK); repo imports under the Python 3.9.25 venv (.venv-test) "
    "with pytest + era-compatible mpmath 1.1.0 + pytest-timeout (environment choice "
    "only, no source workaround); repo used in-place from the clone root. Official "
    "dataset test patch (+2 lines) applied cleanly for verification (/tmp/tp446.diff).",
    BODY))
story.append(Paragraph(
    "Baseline: test_Vector FAILED at base with exactly the reported error "
    "(TypeError: A Vector must be supplied) — logged to /tmp/base_f2p_446.log. With "
    "the fix: test_Vector PASSED. Both official PASS_TO_PASS tests (test_Vector_diffs, "
    "test_vector_var_in_dcm): 2 passed. Full sympy/physics/vector/tests/ suite: 46 "
    "passed / 0 failed (exit 0, /tmp/fixed_full_446.log) with the fix and the test "
    "patch; post-revert (test patch removed, source fix kept) the full suite is "
    "again 46 passed / 0 failed (/tmp/postrevert_446.log). No regressions introduced.",
    BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-14711.diff; logs /tmp/base_f2p_446.log, /tmp/fixed_f2p_p2p_446.log, /tmp/fixed_full_446.log, /tmp/postrevert_446.log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Vector + zero is now the additive identity, fixing the "
    "reported sum(...) TypeError exactly as the official assertion requires, with the "
    "full vector test suite green. Limitations: (1) official verifier not exercised → "
    "resolved: N/A; (2) fresh-chat agent launch with visible model picker not possible "
    "from this automation session (standing deviation, recorded); (3) no screenshot "
    "tooling in-session — terminal/file evidence only; (4) several pytest invocations "
    "returned wrapper-exit inconclusive lines — the pytest tally lines (exit 0 runs) "
    "and saved logs above are the authoritative evidence.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-14711 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-14711", "c6753448b5", "Finished", "N/A", "1 m 0 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")