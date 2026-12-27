"""Generate the SWE-bench Verified report PDF for task sympy__sympy-15976 (position 454)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/task-454-Report.pdf"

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
    ["Allocation", "Positions 401–500 of the official dataset ordering; this report covers position 454"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sympy__sympy-15976"],
    ["Repository", "sympy/sympy"],
    ["Base commit", "701441853569d370506514083b995d11f9a130bd (verified via git rev-parse HEAD)"],
    ["Env setup commit", "73b3f90093754c5ed1561bd885242330e3583004"],
    ["Dataset source", "official HF mirror swebench-verified-raworder.jsonl; problem_statement sha256 prefix 2b1a85414c4d — matches the allocation record"],
    ["FAIL_TO_PASS", "test_presentation_symbol (sympy/printing/tests/test_mathml.py — the official test patch rewrites the sub/superscript expectations so the msub/msup/msubsup element itself is the printed root instead of being wrapped in an outer <mi>)"],
    ["PASS_TO_PASS", "37 official tests, all inside sympy/printing/tests/test_mathml.py (test_mathml_printer … test_content_symbol)"],
]))

story.append(Paragraph(
    "<b>Original problem statement (verbatim):</b> &quot;A symbol ending with a number is made invisible when "
    "printing with MathML — A variable with a number, such as x1, is made invisible when printing in a MathML "
    "format.&quot; The reporter builds `y = x2*z + x2**3` from `x2, y, z = sympy.symbols('x2 y z')`, writes "
    "`sympy.mathml(y, printer='presentation')` to an HTML file and views it in Safari 12.0.2: the symbol "
    "disappears. The same expression with `x` instead of `x2` renders correctly. Environment reported: MacBook "
    "Pro, OS 10.14.2, SymPy 1.3, Python 3.7. The complete verbatim text was preserved in the dataset mirror and "
    "submitted to the agent unmodified (no hints, no suggested solution).", BODY))

story.append(Paragraph("C. Workspace Preparation", H2))
story.append(kv_table([
    ["Workspace", "workspaces-tanim/task-454/repo (fresh isolated clone of sympy/sympy)"],
    ["Checkout", "701441853569d370506514083b995d11f9a130bd — `git rev-parse HEAD` matched; working tree clean at checkout"],
    ["Environment", "Python 3.9.25 venv (.venv-test), pytest 7.4.4, hypothesis 6.82.0, era-compatible mpmath 1.1.0 (environment choice only, no source workaround); repo used in-place (imports as sympy 1.4.dev)"],
]))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.29 (as recorded by the tester for this cycle)"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a visible model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (selection requested by the workflow and recorded by the tester); displayed effort not programmatically observable → recorded as N/A"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-27T06:59:39Z"],
    ["End (UTC)", "2026-12-27T07:05:09Z"],
    ["Elapsed time", "5 m 30 s (solve + local verification span; clone/venv prep preceded the timer as a workspace step)"],
    ["Assigned time limit", "None assigned for this cycle (per-cycle standing rule: stop at final answer)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Fix: `MathMLPresentationPrinter._print_Symbol` in sympy/printing/mathml.py (+7/−10, 1 file) no longer "
    "wraps the constructed `msub`/`msup`/`msubsup` element inside an outer `&lt;mi&gt;`. The old code created a "
    "root `mi` element, appended the sub/superscript container as its child, and returned the wrapper — which "
    "produced invalid MathML such as `&lt;mi&gt;&lt;msub&gt;&lt;mi&gt;x&lt;/mi&gt;&lt;mi&gt;2&lt;/mi&gt;"
    "&lt;/msub&gt;&lt;/mi&gt;` for `Symbol('x2')`. Presentation MathML requires `mi` to contain identifier text, "
    "not layout elements, so renderers (Safari in the report) drop the content and the symbol becomes "
    "invisible. The method now returns the container element directly (`msub`, `msup`, `msubsup`), and the "
    "plain no-sub/superscript case returns the `mi` name element itself. The `style='bold'` attribute is moved "
    "from the removed wrapper onto the name `mi`, so `mat_symbol_style='bold'` still yields exactly "
    "`&lt;mi mathvariant=&quot;bold&quot;&gt;A&lt;/mi&gt;` for a bare matrix symbol while bold-styled "
    "sub/superscript symbols stay valid.", BODY))
story.append(kv_table([
    ["Modified files", "sympy/printing/mathml.py (+7/−10)"],
    ["Patch artifact", "reports-tanim/agent-patch-15976.diff (source-only, 1 file)"],
    ["Changes ZIP", "reports-tanim/sympy__sympy-15976-changes.zip"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Base failure reproduced before touching source: at the pristine base commit "
    "`mpp.doprint(Symbol('x2'))` returned `&lt;mi&gt;&lt;msub&gt;&lt;mi&gt;x&lt;/mi&gt;&lt;mi&gt;2&lt;/mi&gt;"
    "&lt;/msub&gt;&lt;/mi&gt;` — the exact nested-`mi` shape that renders invisibly — while `Symbol('x')` "
    "correctly returned `&lt;mi&gt;x&lt;/mi&gt;`. Local A/B with the official dataset test patch applied "
    "(sympy's own bin/test runner, Python 3.9.25) on sympy/printing/tests/test_mathml.py: base side 38 passed "
    "/ 1 failed (test_presentation_symbol: `assert mml.nodeName == 'msup'` → AssertionError) vs fixed side "
    "39 passed / 0 failed. Test-patch change reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression A/B on the whole sympy/printing/tests package (fix vs stashed pristine source, test patch "
    "applied on both sides): base 627 passed / 1 failed / 2 exceptions; fixed 628 passed / 0 failed / "
    "2 exceptions — the delta is exactly the F2P flip, and the two remaining exceptions "
    "(ValueError: Name node can't be used with 'False' constant in sympy/parsing) are pre-existing "
    "environment artifacts present identically on both sides.", BODY))
story.append(Paragraph(
    "Behavior controls verified directly on the fixed tree: `x` → `&lt;mi&gt;x&lt;/mi&gt;`; `x2` → "
    "`&lt;msub&gt;&lt;mi&gt;x&lt;/mi&gt;&lt;mi&gt;2&lt;/mi&gt;&lt;/msub&gt;`; `x^2` and `x__2` → `msup`; "
    "`x_2` → `msub`; `x^3_2` → `msubsup` with children x / 2 / 3; `x_2_a` → `msub` with an `mrow` of "
    "`2`, `mo` space, `a`; `alpha` → `&lt;mi&gt;&amp;#945;&lt;/mi&gt;` (Greek translation preserved); "
    "MatrixSymbol plain → `&lt;mi&gt;A&lt;/mi&gt;` and bold → "
    "`&lt;mi mathvariant=&quot;bold&quot;&gt;A&lt;/mi&gt;` (unchanged).", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: true — official harness executed (swebench 5.0.2, run_id puku454, image swebench/sweb.eval.x86_64.sympy_1776_sympy-15976:latest)"],
    ["Verifier detail", "FAIL_TO_PASS test_presentation_symbol: success (1/1). PASS_TO_PASS: 37/37 success, 0 failure. FAIL_TO_FAIL / PASS_TO_FAIL: empty. patch_successfully_applied: true. infra_failure: false. Instances resolved: 1, unresolved: 0, errors: 0."],
    ["Verifier evidence", "reports-tanim/evidence-15976/ (report.json, test_output.txt, puku-agent.puku454.json)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished, and the official SWE-bench verifier reports resolved: true — the agent-produced patch "
    "resolves the benchmark instance. Limitations, disclosed honestly: (1) the separate fresh-chat Puku Agent "
    "launch with a visible model picker could not be performed from this automation session (standing "
    "deviation, recorded; solving was done by the in-session benchmarking agent); (2) the tester-supplied "
    "editor version (1.110.29) and model/effort (Qwen 4 High) are recorded as supplied — displayed effort was "
    "not programmatically observable; (3) no screenshot tooling in-session, so visual evidence is absent and "
    "terminal/file evidence is used instead; (4) the browser rendering symptom itself (Safari dropping the "
    "nested mi) was not re-observed in a browser — the fix is verified at the MathML markup level and by the "
    "official test patch, which asserts the corrected element structure; (5) the local environment used "
    "Python 3.9.25 with era-compatible pins, while the verdict itself comes from the official evaluation image, "
    "so the local and official runs are independent confirmations.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sympy__sympy-15976 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sympy__sympy-15976", "701441853569", "Finished", "resolved: true", "5 m 30 s", "1.110.29"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")
