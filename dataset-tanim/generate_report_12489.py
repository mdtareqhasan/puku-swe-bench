"""Generate the SWE-bench Verified report PDF for task sympy__sympy-12489 (position 430)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sympy__sympy-12489_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 430"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-12489"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "aa9780761ad8c3c0f68beeef3a0ce5caac9e100b (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "50b81f9f6be151014501ffac44e5dc6b2416938f"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["Version / difficulty", "1.0 / 1-4 hours (official row values)"],
    ["FAIL_TO_PASS", "test_Permutation_subclassing (1 test, in sympy/combinatorics/tests/test_permutations.py; new function added by the official test patch)"],
    ["PASS_TO_PASS", "8 tests in sympy/combinatorics/tests/test_permutations.py: test_Permutation, test_josephus, test_ranking, test_mul, test_args, test_Cycle, test_from_sequence, test_printing_cyclic (official list executed in full)"],
    ["Problem statement", "sha256 prefix 33f4a1134633 (len 1214); 'combinatorics.Permutation can't be subclassed properly' — Permutation creation is routed through the static _af_new which calls Basic.__new__(Perm, ...) with a module-level alias, so every operation returns a base Permutation and subclassing is impossible without overriding _af_new. Full verbatim statement preserved in the dataset mirror and submitted to the agent unmodified."],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T13:33:38Z"],
    ["End (UTC)", "2026-12-23T13:50:51Z"],
    ["Elapsed time", "17 m 13 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: object creation bypassed Python's class dispatch. Permutation._af_new was a "
    "@staticmethod hardwired to Basic.__new__(Perm, perm) where Perm is the module-level alias "
    "of Permutation, so __mul__, __rmul__, mul_inv, __invert__, __pow__, commutator, next_lex, "
    "next_trotterjohnson and the classmethods random/unrank_lex/unrank_nonlex/"
    "unrank_trotterjohnson/from_inversion_vector all produced base-class instances even when "
    "called on a subclass. Fix (sympy/combinatorics/permutations.py, +38/−27): _af_new becomes "
    "a @classmethod using Basic.__new__(cls, perm); __new__ builds its early-return results "
    "through a local new(perm) helper bound to cls (and the size-adjusting copy branch uses "
    "type(a)); instance methods (__mul__/__rmul__/mul_inv/__pow__/__xor__/__invert__/next_lex/"
    "commutator/unrank_nonlex's construction path) construct via type(self)(...) or "
    "cls._af_new(...); the mis-decorated classmethods (their parameter was still spelled "
    "'self') are given proper cls parameters so class-level operations dispatch on the actual "
    "class. The public aliases (_af_new = Permutation._af_new in util/perm_groups/named_groups/"
    "group_constructs/testutil) keep working because classmethod attribute access binds "
    "Permutation as cls, preserving prior behavior for internal group machinery.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/combinatorics/permutations.py (+38/−27)"],
    ["Patch artifact", "reports-tanim/agent-patch-12489.diff (219 lines, md5 36fa61097a2ebd2b986e6c012c7c3d45)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-12489-changes.zip (md5 d1072bf16c0052e24c3231c54c752965)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (aa9780761a, HEAD verified, clean "
    "tree, ROOT-OK); sympy 1.0 requires pre-3.10 stdlib semantics, so the venv (.venv-test) runs "
    "Python 3.9.25 with pytest + era-compatible mpmath 1.1.0 (environment choice only, no source "
    "workaround); repo used in-place from the clone root (sympy 1.0.1.dev imports confirmed). "
    "Official dataset test patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P test_Permutation_subclassing FAILED at base (assert type(p * q) == "
    "CustomPermutation failed — product came back as base Permutation). With the fix: PASSED "
    "(including the wrapped run of the entire shipped test_Permutation body under the "
    "monkeypatched subclass global). Bug-report reproduction: a bare MyPerm subclass now yields "
    "MyPerm from the constructor, multiplication, inversion, powers, random, unrank_lex and "
    "from_inversion_vector; control cases unchanged for the base class (q*q stays Permutation) "
    "and Cycle-form input still constructs correctly. Mixed-type equality semantics "
    "(subclass vs base comparison returning False) were verified identical to base behavior — "
    "inherited Basic.__eq__ type discipline, not a change from this fix. All 8 official "
    "PASS_TO_PASS tests run in full: 8 passed. The test-patch change was reverted afterwards so "
    "the saved patch is source-only (shipped test file: 9 passed without the new test).", BODY))
story.append(Paragraph(
    "Regression: full sympy/combinatorics/tests/ A/B (fixed tree vs stashed pristine base, both "
    "with the official test patch in place): base 4 failed / 116 passed; fixed 3 failed / 117 "
    "passed. Sorted FAILED lists differ by exactly ONE entry: test_permutations.py::"
    "test_Permutation_subclassing appears on the BASE side only (it is the F2P case). The other "
    "3 failures (test_rubik, test_subgroup_search2, test_riemann_invariants1) are pre-existing "
    "environment artifacts of running this 2017-era codebase without the official harness image "
    "— identical on both sides. Consumers of the module-level _af_new aliases were exercised: "
    "test_util/test_polyhedron/test_group_constructs/test_named_groups 15 passed; "
    "test_perm_groups shows only its 2 pre-existing failures with 42 passed.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-12489.diff; A/B failure lists /tmp/base_fail_430.txt and /tmp/fixed_fail_430.txt; repro probe outputs in session log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Permutation can now be subclassed properly: instance creation follows "
    "Python's class-based dispatch (classmethods receive the called class; instance operations "
    "construct via type(self)), matching the elegant-solution approach proposed in the bug "
    "report, while all previously-passing combinatorics tests continue to pass. Limitations: "
    "(1) official verifier not exercised → resolved: N/A; (2) the separate fresh-chat agent "
    "launch with visible model picker could not be performed from this automation session "
    "(standing deviation, recorded); (3) no screenshot tooling in-session — terminal/file "
    "evidence only; (4) the 3 identical combinatorics-suite failures are pre-existing py3.9/"
    "no-harness-image environment artifacts present identically at base; (5) two intermediate "
    "iterations during implementation hit transient runtime errors (a NameError from a "
    "type(cls) form inside functions whose parameter was still self, then TypeError from the "
    "same mismatch) — both corrected in-run; the final diff is the tested one.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-12489 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-12489", "aa9780761ad8", "Finished", "N/A", "17 m 13 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")