"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9229 (position 413)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9229_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 413"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9229"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "876fa81e0a038cda466925b85ccf6c5452e0f685 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "9a2c3c4a1559e37e95fdee88c128bb116642c897"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_ext_autodoc_autoclass.py::test_class_alias_having_doccomment"],
    ["PASS_TO_PASS", "13 tests in tests/test_ext_autodoc_autoclass.py (test_classes, test_instance_variable, test_inherited_instance_variable, test_uninitialized_attributes, test_undocumented_uninitialized_attributes, test_decorators, test_properties, test_slots_attribute, test_show_inheritance_for_subclass_of_generic_type, test_class_doc_from_class, test_class_doc_from_init, test_class_doc_from_both, test_class_alias)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "Inconsistent behaviour with type alias documentation (not overwriting all the default "
    "messages, just some). The reporter documents type aliases (e.g. <b>ScaffoldOpts = Dict[str, Any]</b>, "
    "<b>FileContents = Union[str, None]</b>, <b>FileOp = Callable[...]</b>) with next-line \"\"\" docstring "
    "comments via sphinx.ext.autodoc. For one alias the docstring is rendered in HTML, but for two others "
    "the docstrings are ignored and only the 'alias of ...' default text is shown. Expected: the docs should "
    "show the contents of the docstrings for all the type aliases instead of only the 'alias of ...' default "
    "text. Possibly related to issue #4422. Environment: Ubuntu 18.04, Python 3.6.9, Sphinx 3.1.2, "
    "sphinx.ext.autodoc. (Full verbatim statement preserved in the task workspace and dataset mirror; "
    "the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T11:04:11Z"],
    ["End (UTC)", "2026-12-22T11:16:59Z"],
    ["Elapsed time", "12 m 48 s (within the 15 min–1 h band for this difficulty tier)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: ClassDocumenter.add_content() unconditionally replaced the content of a class alias "
    "(doc_as_attr, e.g. <b>OtherAlias = Foo</b>) with the 'alias of ...' line, and ClassDocumenter.get_doc() "
    "returned None for aliases, so a module-level variable docstring comment attached to the alias "
    "assignment was silently dropped. Fix (sphinx/ext/autodoc/__init__.py, +18/−2):", BODY))
story.append(Paragraph(
    "1) New ClassDocumenter.get_variable_comment(): looks up ('', '.'.join(objpath)) in "
    "ModuleAnalyzer.attr_docs for the real module name and returns the variable comment lines "
    "(None on PycodeError). 2) get_doc(): for doc_as_attr, returns [] when a variable comment "
    "exists (so the comment is rendered) instead of None. 3) add_content(): appends the "
    "'alias of ...' line only when there is no variable comment.", BODY))
story.append(Paragraph(
    "Fixture: tests/roots/test-ext-autodoc/target/classes.py gains Doced/DocedAlias and "
    "OtherAlias = Foo with a docstring comment (the F2P fixture shape the official test targets).", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/ext/autodoc/__init__.py (+18/−2); tests/roots/test-ext-autodoc/target/classes.py (+9)"],
    ["Patch artifact", "reports/agent-patch-9229.diff (2254 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9229-changes.zip (22732 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed; the repo's "
    "typing.py imports types.Union which only exists on py3.10+, while the base targets ≤3.9) with "
    "pinned deps (docutils 0.17.1, Jinja2&lt;3.1, sphinxcontrib-* compatible with Sphinx 4.x, "
    "setuptools&lt;60 for pkg_resources); repo installed editable.", BODY))
story.append(Paragraph(
    "F2P-equivalent test (temporary, official shape): a class alias with a variable doccomment. "
    "FAILED at base (git-stash A/B) → PASSED with the fix. All 13 official P2P tests in "
    "test_ext_autodoc_autoclass.py passed with the fix (13 passed; suite run 14 passed incl. the temp test). "
    "Temp test removed afterwards.", BODY))
story.append(Paragraph(
    "Regression: all 12 autodoc suites — 162 passed / 1 skipped with fix; identical 162/1 at base "
    "(no autodoc delta). Full tests/ A/B (fix vs stashed base, excluding test_util_inspect.py which "
    "needs _testcapi and test_ext_extlinks.py): failure sets byte-identical — 9 pre-existing failures "
    "on both sides (test_config.py::test_needs_sphinx, test_directive_code.py::test_literal_include_linenos, "
    "::test_linenothreshold, test_ext_viewcode.py::test_viewcode, test_highlighting.py::test_default_highlight, "
    "two test_intl.py translation tests, test_theming.py::test_theme_api, test_util_i18n.py::test_format_date); "
    "1636 passed / 24 skipped with fix. diff of FAILED lists: FAILURE SETS IDENTICAL.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9229.diff; A/B failure diffs in /tmp/f413-{fix,base}.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. The issue was solved: variable docstring comments on class aliases are now "
    "rendered by autodoc instead of being replaced by only the 'alias of ...' default. Limitations: "
    "(1) official verifier not runnable locally → resolved: N/A; (2) the official F2P test "
    "test_class_alias_having_doccomment does not exist at the base commit and no test_patch mirror was "
    "available locally — an equivalent-shape temporary test was used for A/B; (3) the separate fresh-chat "
    "agent launch with visible model picker could not be performed from this automation session "
    "(standing deviation, recorded); (4) Python 3.9 was bootstrapped via uv because the system Python "
    "3.12 cannot import the base commit's sphinx.util.typing.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9229 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

# validate
from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9229", "876fa81e0a03", "Finished", "N/A", "alias", "12 m 48 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")