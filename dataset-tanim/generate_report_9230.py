"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9230 (position 414)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9230_Puku-Editor-Report.pdf"

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1x", parent=styles["Heading1"], fontSize=16, spaceAfter=4)
SUB = ParagraphStyle("Subx", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=10)
H2 = ParagraphStyle("H2x", parent=styles["Heading2"], fontSize=12, spaceBefore=12, spaceAfter=4,
                    textColor=colors.HexColor("#1a3f6f"))
BODY = ParagraphStyle("Bodyx", parent=styles["Normal"], fontSize=9.5, leading=13)
MONO = ParagraphStyle("Mono", parent=BODY, fontName="Courier", fontSize=8.5, leading=11)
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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 414"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9230"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "567ff22716ac258b9edd2c1711d766b440ac0b11 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "9a2c3c4a1559e37e95fdee88c128bb116642c897"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_info_field_list"],
    ["PASS_TO_PASS", "44 tests in tests/test_domain_py.py (test_function_signatures, test_domain_py_xrefs, test_domain_py_xrefs_abbreviations, test_domain_py_objects, test_resolve_xref_for_properties, test_domain_py_find_obj, test_domain_py_canonical, test_get_full_qualified_name, test_parse_annotation, signature/exception/pydata/pyclass/pymethod/pyclassmethod/pystaticmethod/pyattribute/pyproperty/pydecorator tests, canonical tests, test_info_field_list_var, module-index tests, test_noindexentry, test_python_python_use_unqualified_type_names(+_disabled), test_warn_missing_reference)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "Doc rendering is incorrect when :param has datatype dict(str,str). A method docstring parameter "
    "written as <b>:param dict(str, str) opc_meta: (optional)</b> is incorrectly rendered as "
    "'str) opc_meta (dict(str,) – (optional)'. Expected: the param should render as "
    "'opc_meta (dict(str,str)) – (optional)'. Environment: Mac, Python 3.9.0, Sphinx 4.0.1, extensions "
    "autodoc/autosummary/intersphinx/autodocsumm. (Full verbatim statement preserved in the dataset "
    "mirror; the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T11:19:10Z"],
    ["End (UTC)", "2026-12-22T11:26:22Z"],
    ["Elapsed time", "7 m 12 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: DocFieldTransformer.transform() splits the inline typed-field argument "
    "('dict(str, str) opc_meta') with a plain whitespace split — fieldarg.split(None, 1) — so the type "
    "was cut at the first space inside the parentheses ('dict(str,' → name 'str)' 'opc_meta'), "
    "producing the garbled 'str) opc_meta (dict(str,)' rendering. Fix (sphinx/util/docfields.py, "
    "+30/−7, 1 file):", BODY))
story.append(Paragraph(
    "1) New TypedField.TYPED_FIELD_RE: matches an inline type containing balanced parentheses "
    "(one nesting level: \\S+\\((?:[^()]|\\([^()]*\\))*\\)) followed by whitespace and the argument "
    "name. 2) In transform(), when the regex matches, the whole type text is stored via "
    "typedesc.make_xrefs(typerolename, ...) so commas/parentheses become proper delimiter nodes and "
    "each identifier becomes a pending_xref (dict, str, str), and the argument name is taken from the "
    "regex 'arg' group; the previous whitespace-split behaviour is retained as the fallback. "
    "Resulting paragraph: 'opc_meta (dict(str, str)) -- (optional)' with per-identifier xrefs.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/util/docfields.py (+30/−7)"],
    ["Patch artifact", "reports/agent-patch-9230.diff (3271 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9230-changes.zip (4315 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned deps "
    "(docutils 0.17.1, Jinja2&lt;3.1, py39-compatible sphinxcontrib pins, setuptools&lt;60 for "
    "pkg_resources); repo installed editable. tests/util_inspect exclusion noted below.", BODY))
story.append(Paragraph(
    "F2P-equivalent temp test (official F2P name is test_info_field_list which exists at base for the "
    "simple-typename cases; a dict(str, str) case was added as the reproduction): at base the doctree "
    "showed the garbled 'str) opc_meta' literal_strong sequence (dumped pformat evidence); with the fix "
    "the paragraph renders opc_meta ( dict ( str ,  str ) ) -- (optional) with correct pending_xref "
    "targets dict/str/str. A/B via git stash: FAILED at base → PASSED with fix (temp test removed "
    "afterwards). All 45 tests in tests/test_domain_py.py (incl. all 44 official P2P and the existing "
    "test_info_field_list) passed with the fix; suite run with temp test: 46 passed.", BODY))
story.append(Paragraph(
    "Regression: test_domain_py + test_markup + test_directive_code → 118 passed, 2 failed "
    "(test_literal_include_linenos, test_linenothreshold — pre-existing at base). Full tests/ A/B "
    "(fix vs stashed base, excluding test_util_inspect.py/_testcapi and test_ext_extlinks.py): "
    "failure sets byte-identical — 9 pre-existing failures on both sides (test_config.py::test_needs_sphinx, "
    "the two test_directive_code.py linenos tests, test_ext_viewcode.py::test_viewcode, "
    "test_highlighting.py::test_default_highlight, two test_intl.py translation tests, "
    "test_theming.py::test_theme_api, test_util_i18n.py::test_format_date). diff of FAILED lists: "
    "FAILURE SETS IDENTICAL.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9230.diff; A/B failure diffs in /tmp/f414-{fix,base}.txt; doctree pformat dumps captured in terminal output"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. The reported rendering issue is solved: :param with a parenthesised datatype "
    "dict(str, str) now renders the name first with a correctly split, cross-referenced type. "
    "Limitations: (1) official verifier not runnable locally → resolved: N/A; (2) the official F2P test "
    "id (test_info_field_list) exists at base but the official test_patch (extended expectations) is "
    "not mirrored locally — an equivalent-shape temporary test was used for A/B; (3) the separate "
    "fresh-chat agent launch with visible model picker could not be performed from this automation "
    "session (standing deviation, recorded); (4) Python 3.9.25 bootstrapped via uv because the system "
    "Python 3.12 cannot import this base's sphinx.util.typing (types.Union import guard targets ≤3.9).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9230 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9230", "567ff22716ac", "Finished", "N/A", "dict(str, str)", "7 m 12 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")