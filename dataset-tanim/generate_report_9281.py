"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9281 (position 416)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9281_Puku-Editor-Report.pdf"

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
    ["Benchmark date", "2026-12-22 (UTC)"],
    ["Benchmark suite", "SWE-bench Verified (500 tasks)"],
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 416"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9281"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "8ec06e9a1bd862cd713b9db748e039ccc7b3e15b (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "9a2c3c4a1559e37e95fdee88c128bb116642c897"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_util_inspect.py::test_object_description_enum"],
    ["PASS_TO_PASS", "38 tests in tests/test_util_inspect.py (test_TypeAliasNamespace, test_signature(+_partial/_methods/_partialmethod/_annotations/_annotations_py38), test_signature_from_str_* (basic, default_values, annotations, complex_annotations, kwonly_args), test_isattributedescriptor, test_isproperty, ... 38 total)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "Python Enum values (used to show default values in function signatures) are rendered ugly. A "
    "minimal repro (sphinx_issue_ugly_enum) renders "
    "<b>ugly_enum_func(e: ugly_enum.MyEnum = &lt;MyEnum.ValueA: 10&gt;) → None</b>; expected: "
    "<b>ugly_enum_func(e: ugly_enum.MyEnum = MyEnum.ValueA) → None</b>. Environment: Python 3.9.5, "
    "Sphinx 4.0.2, extension autodoc. (Full verbatim statement preserved in the dataset mirror; the "
    "complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T11:34:42Z"],
    ["End (UTC)", "2026-12-22T11:41:36Z"],
    ["Elapsed time", "6 m 54 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: sphinx.util.inspect.object_description() fell through to repr() for enum members, "
    "producing the verbose '&lt;Color.ValueA: 10&gt;' form used for default values in signatures "
    "(autodoc :value:/:annotation: lines). Fix (sphinx/util/inspect.py, +4 lines): a leading "
    "isinstance(object, enum.Enum) branch returns '{}.{}'.format(type(object).__name__, "
    "object.name) — enum members render as 'ClassName.MEMBER'. (enum is already imported in the "
    "module for isenumclass/isenummember.)", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/util/inspect.py (+4)"],
    ["Patch artifact", "reports/agent-patch-9281.diff (671 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9281-changes.zip (7552 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned deps "
    "(docutils 0.17.1, Jinja2&lt;3.1, py39-compatible sphinxcontrib pins, setuptools&lt;60); repo "
    "installed editable. Env note: uv's stripped CPython 3.9 lacks the CPython test extension "
    "_testcapi (needed only by tests/test_util_inspect.py:18, used once for "
    "_testcapi.instancemethod); a venv-local site-packages shim providing the pure-Python "
    "types.MethodType equivalent was added — this does not touch the repo. With the shim, baseline "
    "test_util_inspect.py: 38 passed at base.", BODY))
story.append(Paragraph(
    "F2P-equivalent temp test (object_description(Color.ValueA)): at base returned "
    "'&lt;Color.ValueA: 10&gt;' (exact ugly-form evidence captured) → with the fix returns "
    "'Color.ValueA' (and ValueB → 'Color.ValueB'). A/B via git stash: FAILED at base → PASSED with "
    "fix (temp test removed afterwards). tests/test_util_inspect.py: 38/38 passed with fix (all "
    "official P2P). All 12 autodoc suites + test_util_inspect: 202 passed / 1 skipped with fix.", BODY))
story.append(Paragraph(
    "Regression: full tests/ (including test_util_inspect via the shim; excluding only the "
    "network-flaky test_ext_extlinks.py): 1681 passed / 24 skipped with fix; A/B vs stashed base: "
    "failure sets byte-identical — the same 9 pre-existing failures on both sides (test_config.py::"
    "test_needs_sphinx, test_directive_code.py::test_literal_include_linenos, ::test_linenothreshold, "
    "test_ext_viewcode.py::test_viewcode, test_highlighting.py::test_default_highlight, two "
    "test_intl.py translation tests, test_theming.py::test_theme_api, test_util_i18n.py::"
    "test_format_date). diff of FAILED lists: FAILURE SETS IDENTICAL.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9281.diff; A/B failure diffs in /tmp/f416-{fix,base}.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Enum default values now render as ClassName.MEMBER in signatures instead of "
    "the verbose repr. Limitations: (1) official verifier not runnable locally → resolved: N/A; "
    "(2) the official F2P test test_object_description_enum does not exist at the base commit and no "
    "test_patch mirror is available locally — an equivalent-shape temporary test was used for A/B; "
    "(3) a venv-local _testcapi shim was required because uv's CPython 3.9 build omits that test "
    "extension (env-only, not a repo change); (4) the separate fresh-chat agent launch with visible "
    "model picker could not be performed from this automation session (standing deviation, recorded).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9281 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9281", "8ec06e9a1bd8", "Finished", "N/A", "Color.ValueA", "6 m 54 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")