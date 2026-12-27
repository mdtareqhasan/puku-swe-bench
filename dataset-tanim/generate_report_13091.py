"""Generate the SWE-bench Verified report PDF for task sympy__sympy-13091 (position 432)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-13091_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 432"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-13091"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "d1320814eda6549996190618a21eaf212cfd4d1e (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "ec9e3c0436fbff934fa84e22bf07f1b3ef5bfac3"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["Version / difficulty", "1.1 / 15 min - 1 hour (official row values); eval type pass_and_fail"],
    ["FAIL_TO_PASS", "test_equality (sympy/core/tests/test_basic.py) and test_comparisons_with_unknown_type (sympy/core/tests/test_numbers.py) — extended by the official test patch (+37 basic / +84 numbers lines)"],
    ["PASS_TO_PASS", "89 tests across sympy/core/tests (names resolved to 103 pytest node ids incl. multi-file names such as test_subs/test_atoms); official list executed in full"],
    ["Problem statement", "sha256 prefix 56dd1975c2cd (len 1823); 'Return NotImplemented, not False, upon rich comparison with unknown type' — Number.__eq__/__ne__ returned plain False for objects that cannot be sympified, so custom classes could never establish symmetric equality; the report notes basic.py's rich-comparison path. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T14:18:44Z"],
    ["End (UTC)", "2026-12-23T14:39:35Z"],
    ["Elapsed time", "20 m 51 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: when comparing a sympy Number with an object that cannot be converted "
    "(a plain Python class instance), Basic.__eq__ raised/returned nothing usable and "
    "Float/Rational/Integer __eq__ swallowed SympifyError and returned plain False — "
    "permanently killing equality even though the other operand might define a symmetric "
    "__eq__. Fix (+47/−9, 2 files): (1) sympy/core/basic.py Basic.__eq__ now returns "
    "NotImplemented on SympifyError (and __ne__ propagates it) so the interpreter falls "
    "back to the reflected operand; (2) sympy/core/numbers.py Float.__eq__ and "
    "Rational.__eq__ return NotImplemented on SympifyError AND at their tails (previously "
    "implicit None / unreachable paths), and after successful sympification a non-Number "
    "expression explicitly returns False to preserve structural semantics; (3) all four "
    "mis-decorated '__ne__: return not self.__eq__(other)' bodies (~1283, 1744, 2122, 3358) "
    "are guarded to propagate NotImplemented instead of computing 'not NotImplemented'. "
    "Ordering methods (__lt__/__le__/__gt__/__ge__) were left raising TypeError('Invalid "
    "comparison …') exactly as before, per the shipped assertions raises(TypeError, lambda: "
    "n < foo). An intermediate broader variant leaked a truthy NotImplemented into "
    ".has()-matching code paths (test_has_piecewise regressed); the delegation was narrowed "
    "to genuinely unsympifiable operands, which removed the leak.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/core/basic.py (+10/−2), sympy/core/numbers.py (+37/−7)"],
    ["Patch artifact", "reports-tanim/agent-patch-13091.diff (122 lines, md5 e72bbaddd3d9c48bf98bd9d980c8268c)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-13091-changes.zip (md5 ed680d3d3186a9407f830b8f27014a9e)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (d1320814ed, HEAD verified, clean "
    "tree, ROOT-OK); the repo imports as sympy 1.1.2.dev under the Python 3.9.25 venv "
    "(.venv-test) with pytest + era-compatible mpmath 1.1.0 (environment choice only, no "
    "source workaround); repo used in-place from the clone root. Official dataset test "
    "patch applied cleanly for verification (/tmp/tp432.diff).", BODY))
story.append(Paragraph(
    "Baseline: BOTH F2P tests FAILED at base ('assert b == bar' in test_equality; the "
    "custom-class symmetry assertions in test_comparisons_with_unknown_type). With the fix: "
    "both PASSED, together and individually. The official 89 PASS_TO_PASS names (103 node "
    "ids) run in full: 103 passed at base AND 103 passed on the fixed tree. Probe controls: "
    "x == Integer(4) stays False; Integer(4).__eq__(Symbol/Add/Pow/BooleanTrue) returns False "
    "(no NotImplemented leak into .has()); oo/-oo/zoo/nan remain unequal to any custom class; "
    "all eight comparison operators against unknown types still raise TypeError; Foo (no "
    "__eq__) yields inequality both directions.", BODY))
story.append(Paragraph(
    "Regression: full sympy/core/tests suite A/B (fixed tree vs stashed pristine base, test "
    "patch reverted on both sides): base 103 failed / 1426 passed; fixed 103 failed / 1426 "
    "passed. Sorted FAILED lists are IDENTICAL (diff empty) — zero regression. The 103 "
    "failures are pre-existing environment artifacts of running this 1.1-era codebase without "
    "the official harness image (dominated by test_args.py signature checks; including "
    "test_mpmath_issues and test_NumberSymbol_comparison-adjacent entries proven identical at "
    "base by stash-bisect). The earlier single regression introduced mid-run "
    "(test_expr.py::test_has_piecewise, truthy NotImplemented consumed by _has_matcher) was "
    "eliminated by narrowing the delegation scope; it does not appear in the final FAILED "
    "lists.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-13091.diff; A/B failure lists /tmp/base_fail_432.txt vs /tmp/fixed_fail_narrow_432.txt (identical); P2P logs /tmp/{base,fixed}_p2p_432.log (103 passed each)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Rich comparisons between Numbers and unknown types now follow Python "
    "protocol semantics: NotImplemented is returned when no conversion is possible, letting "
    "the reflected operand decide, while every previously-passing core-suite behavior is bit-"
    "for-bit preserved (identical FAILED lists base vs fixed). Limitations: (1) official "
    "verifier not exercised → resolved: N/A; (2) the separate fresh-chat agent launch with "
    "visible model picker could not be performed from this automation session (standing "
    "deviation, recorded); (3) no screenshot tooling in-session — terminal/file evidence "
    "only; (4) the 103 identical core-suite failures are pre-existing py3.9/no-harness-image "
    "artifacts present identically at base; (5) one mid-run regression (test_has_piecewise) "
    "was introduced by an over-broad first variant and fully resolved by the narrowing edit — "
    "the saved diff is the final tested one; the stale earlier patch copy (md5 e7ea6472…, "
    "115 lines) was superseded and regenerated; (6) one apply_patch attempt failed on "
    "whitespace-context mismatch and was reapplied after re-reading the file with exact "
    "context.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-13091 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-13091", "d1320814eda", "Finished", "N/A", "20 m 51 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")