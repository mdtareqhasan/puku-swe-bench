"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9258 (position 415)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9258_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 415"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9258"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "06107f838c28ab6ca6bfc2cc208e15997fcb2146 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "9a2c3c4a1559e37e95fdee88c128bb116642c897"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_info_field_list_piped_type"],
    ["PASS_TO_PASS", "45 tests in tests/test_domain_py.py (test_function_signatures, test_domain_py_xrefs(+_abbreviations), test_domain_py_objects, test_resolve_xref_for_properties, test_domain_py_find_obj, test_domain_py_canonical, test_get_full_qualified_name, test_parse_annotation, signature/exception/pydata/pyclass/pymethod/pyclassmethod/pystaticmethod/pyattribute/pyproperty/pydecorator tests, canonical tests, test_info_field_list(+_var), module-index tests, test_noindexentry, test_python_python_use_unqualified_type_names(+_disabled), test_warn_missing_reference, ...)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "[RFE] Support union types specification using | (vertical bar/pipe). Please add a support for "
    "specifying multiple types acceptable for a parameter/attribute/variable. Use case: a function "
    "accepting both <b>bytes</b> and <b>str</b> would document <b>:type text: bytes | str</b> in its "
    "docstring. Such a syntax is already supported by e.g. PyCharm. (Full verbatim statement preserved "
    "in the dataset mirror; the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T11:27:58Z"],
    ["End (UTC)", "2026-12-22T11:33:14Z"],
    ["Elapsed time", "5 m 16 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: PyXrefMixin.make_xrefs() splits a type string into xref sub-targets at the delimiter "
    "regex (\\s*[\\[\\](,),] | or | ...). The pipe character was not a delimiter, so "
    "'bytes | str' became a single reftarget 'bytes | str' with one unresolvable pending_xref and no "
    "per-identifier cross-references. Fix (sphinx/domains/python.py, +1/−1, 1 line): add | to the "
    "delimiter character class in the delims regex — "
    "(\\s*[\\[\\](,|](?:\\s*or\\)?\\s* | \\s+or\\s+ | \\\\.\\.). The pipe (with surrounding spaces) "
    "now renders as a literal delimiter node between two properly-targeted pending_xrefs (bytes, str), "
    "matching the existing ',' / '[' / 'or' union handling.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/domains/python.py (+1/−1)"],
    ["Patch artifact", "reports/agent-patch-9258.diff (652 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9258-changes.zip (12141 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned deps "
    "(docutils 0.17.1, Jinja2&lt;3.1, py39-compatible sphinxcontrib pins, setuptools&lt;60 for "
    "pkg_resources); repo installed editable. Baseline tests/test_domain_py.py: 45 passed at base.", BODY))
story.append(Paragraph(
    "F2P-equivalent temp test (:param text: + :type text: bytes | str): at base the doctree held a "
    "single pending_xref with reftarget 'bytes | str' (pformat dump evidence) → with the fix it "
    "renders text ( bytes | str ) with pending_xref targets 'bytes' and 'str' each carrying "
    "py:module/py:class. A/B via git stash: FAILED at base → PASSED with fix (temp test removed "
    "afterwards). tests/test_domain_py.py: 45 passed with fix (incl. all official P2P and existing "
    "test_info_field_list). Combined temp + domain_py + markup run: 82 passed.", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fix vs stashed base, excluding test_util_inspect.py/_testcapi and "
    "test_ext_extlinks.py): failure sets byte-identical — 9 pre-existing failures on both sides "
    "(test_config.py::test_needs_sphinx, test_directive_code.py::test_literal_include_linenos, "
    "::test_linenothreshold, test_ext_viewcode.py::test_viewcode, "
    "test_highlighting.py::test_default_highlight, two test_intl.py translation tests, "
    "test_theming.py::test_theme_api, test_util_i18n.py::test_format_date). diff of FAILED lists: "
    "FAILURE SETS IDENTICAL.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9258.diff; A/B failure diffs in /tmp/f415-{fix,base}.txt; doctree pformat dumps captured in terminal output"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. The RFE is implemented: pipe-union types (bytes | str) in :type fields are "
    "split into properly cross-referenced identifiers. Limitations: (1) official verifier not "
    "runnable locally → resolved: N/A; (2) the official F2P test test_info_field_list_piped_type does "
    "not exist at the base commit and no test_patch mirror is available locally — an equivalent-shape "
    "temporary test was used for A/B; (3) the separate fresh-chat agent launch with visible model "
    "picker could not be performed from this automation session (standing deviation, recorded); "
    "(4) Python 3.9.25 bootstrapped via uv because the system Python 3.12 cannot import this base's "
    "sphinx.util.typing.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9258 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9258", "06107f838c28", "Finished", "N/A", "bytes | str", "5 m 16 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")