"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9461 (position 419)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9461_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 419"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9461"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "939c7bb7ff7c53a4d27df067cea637540f0e1dad (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "336605b8e4b14c5da9f4d872fb730dc6894edb77"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_pyproperty; tests/test_ext_autodoc_autoclass.py::test_properties; tests/test_ext_autodoc_autoproperty.py::test_class_properties"],
    ["PASS_TO_PASS", "59 tests (56 in tests/test_domain_py.py incl. test_info_field_list*, test_module_index*, test_canonical*; 12 in tests/test_ext_autodoc_autoclass.py; 1 in tests/test_ext_autodoc_autoproperty.py::test_properties — full official list executed)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "<b>Methods decorated with @classmethod and @property do not get documented.</b> Since Python "
    "3.9 class methods can wrap other descriptors such as property() (py3.9+ 'class property'). "
    "Accessing BaseClass.class_property evaluates the property, so type(...) returns the type of "
    "the returned object (e.g. int) and Sphinx never sees the property's docstring. Regular "
    "@property methods are documented fine. Expected: methods decorated with both @classmethod "
    "and @property should be documented appropriately. (Full verbatim statement preserved in the "
    "dataset mirror; the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T12:06:14Z"],
    ["End (UTC)", "2026-12-22T12:37:38Z"],
    ["Elapsed time", "31 m 24 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: a @classmethod @property descriptor evaluates to the property's return value when "
    "accessed through the class, so autodoc documented the evaluated value (e.g. int's own "
    "docstring) instead of the property. Fix (3 files, +39/−2):", BODY))
story.append(Paragraph(
    "1) sphinx/ext/autodoc/importer.py — get_class_members() and import_object() substitute the "
    "raw property descriptor (classmethod.__func__) for class properties instead of the evaluated "
    "value; import_object() also records object_name so the parent lookup stays correct. "
    "2) sphinx/ext/autodoc/__init__.py — PropertyDocumenter.can_document_member() unwraps the "
    "classmethod descriptor; new _is_classproperty() helper detects the @classmethod @property "
    "definition via parent.__dict__ and add_directive_header() emits the ':classmethod:' option. "
    "3) sphinx/domains/python.py — PyProperty gains the 'classmethod' flag option and renders the "
    "'class property' signature prefix.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/domains/python.py (+3); sphinx/ext/autodoc/__init__.py (+16); sphinx/ext/autodoc/importer.py (+18/−2)"],
    ["Patch artifact", "reports/agent-patch-9461.diff (5065 B)"],
    ["Changes ZIP", "reports/sandbox-changes-9461.zip (22815 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned "
    "deps (docutils 0.17.1, Jinja2&lt;3.1, py39-compatible sphinxcontrib pins, setuptools&lt;60); "
    "repo installed editable (Sphinx 4.2.0). A venv-local _testcapi shim (from task-416's venv) "
    "was added so test_util_inspect.py can collect on uv's stripped CPython 3.9 — env-only, not a "
    "repo change. Diagnosis was evidence-driven: the base run rendered int's own docstring for "
    "clsprop; instrumented tracing (monkeypatched get_class_members/filter_members/resolve paths "
    "in throwaway temp tests, all removed) showed the documenter receiving the evaluated value, "
    "locating both the member-collection path and the per-name import path.", BODY))
story.append(Paragraph(
    "Official verification with the real dataset test patch (tests/ changes from "
    "test_patch_9461.diff applied, fixture prop1/prop2): all 3 F2P tests FAILED at base source "
    "(git-stash A/B: test_pyproperty 'unknown option classmethod' + node-count diff; "
    "test_properties index-7 diff; test_class_properties missing ':classmethod:' line) → all 4 "
    "target tests (incl. the rewritten test_properties in autoproperty) PASSED with the fix. "
    "All 59 official PASS_TO_PASS tests: 59 passed with the fix. The official test-patch changes "
    "were reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fix+test-patch vs stashed base, excluding network-flaky "
    "test_build_linkcheck.py and test_ext_extlinks.py): 9 failed / 1667 passed / 24 skipped with "
    "fix vs 9 failed / 1666 passed / 24 skipped at base; diff of FAILED lists reported "
    "'FAILURE SETS IDENTICAL' — the same 9 pre-existing failures on both sides (test_config.py::"
    "test_needs_sphinx, test_directive_code.py::test_literal_include_linenos, ::test_linenothreshold, "
    "test_ext_viewcode.py::test_viewcode, test_highlighting.py::test_default_highlight, two "
    "test_intl.py translation tests, test_theming.py::test_theme_api, test_util_i18n.py::"
    "test_format_date). The single passed-count delta is the new F2P test_class_properties.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9461.diff; A/B failure lists /tmp/f419-{fix,base}.txt; full logs /tmp/full419-{fix,base}.log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Class properties (@classmethod @property) are now documented with their "
    "property docstring, type and a ':classmethod:' marker, rendering as 'class property' in the "
    "Python domain. Limitations: (1) official verifier not runnable locally → resolved: N/A; "
    "(2) the separate fresh-chat agent launch with visible model picker could not be performed "
    "from this automation session (standing deviation, recorded); (3) no screenshot tooling in "
    "session — terminal/file evidence only; (4) several intermediate fix iterations (member-loop "
    "only, predicate-only) were superseded in-session by the final three-file change — the saved "
    "patch is the final tested diff; (5) the pyarrow/pandas-free parquet read caveat applies to "
    "metadata extraction (jsonl mirror used).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9461 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9461", "939c7bb7ff7c", "Finished", "N/A", "classmethod", "31 m 24 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")