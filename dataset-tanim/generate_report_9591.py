"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9591 (position 420)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9591_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 420"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9591"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "9ed054279aeffd5b1d0642e2d24a8800389de29f (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "336605b8e4b14c5da9f4d872fb730dc6894edb77"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_pyproperty"],
    ["PASS_TO_PASS", "44 tests (41 in tests/test_domain_py.py incl. test_pyattribute, test_pydecorator_signature, test_info_field_list*, test_canonical*, test_module_index*, test_resolve_xref_for_properties; plus 3 further domain tests — full official list executed)"],
]))

story.append(Paragraph(
    "<b>Cross-references don't work in property's type annotations.</b> A documented type in a "
    "property's type annotation does not get cross-referenced: classes documented with autodoc "
    "show <b>@property def end(self) -&gt; Point</b> whose ':type: Point' annotation renders as "
    "plain text instead of a pending_xref link to the documented Point class. Expected: the "
    "documented type in the property's type annotation is cross-referenced. (Full verbatim "
    "statement preserved in the dataset mirror; the complete text was submitted to the agent "
    "unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T12:40:20Z"],
    ["End (UTC)", "2026-12-22T12:55:43Z"],
    ["Elapsed time", "15 m 23 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: PyProperty.handle_signature rendered the ':type:' annotation as a plain "
    "desc_annotation text node (addnodes.desc_annotation(typ, ': ' + typ)), so the type name "
    "never became a cross-reference. The sibling PyObject/PY Attribute path already did it "
    "correctly via _parse_annotation. Fix (sphinx/domains/python.py, +2/−1): PyProperty."
    "handle_signature now parses the type with _parse_annotation(typ, self.env) and emits "
    "desc_annotation(typ, '', nodes.Text(': '), *annotations), producing pending_xref nodes "
    "for the type — exactly mirroring the attribute path.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/domains/python.py (+2/−1)"],
    ["Patch artifact", "reports/agent-patch-9591.diff (521 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9591-changes.zip (12346 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned "
    "deps (docutils 0.17.1, Jinja2&lt;3.1, MarkupSafe&lt;2.1, setuptools&lt;60, py39-compatible "
    "sphinxcontrib pins, html5lib); repo installed editable (Sphinx 4.2.0). A venv-local "
    "_testcapi shim (copied from task-416's venv) was added so test_util_inspect.py can collect "
    "on uv's stripped CPython 3.9 — env-only, not a repo change. Baseline tests/test_domain_py."
    "py at base: 45 passed.", BODY))
story.append(Paragraph(
    "Official verification with the real dataset test patch (dataset/test_patch_9591.diff "
    "applied): F2P tests/test_domain_py.py::test_pyproperty FAILED at base ('The node[0]...' "
    "assertion — annotation rendered as plain text, no pending_xref) → PASSED with the fix. "
    "All 44 official PASS_TO_PASS tests: 44 passed with the fix. The test-patch change was "
    "reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fix+test-patch vs stashed base, excluding network-flaky "
    "test_build_linkcheck.py and test_ext_extlinks.py): 9 failed / 1672 passed / 24 skipped on "
    "both sides; diff of FAILED lists reported 'FAILURE SETS IDENTICAL' — the same 9 "
    "pre-existing failures on both sides (test_config.py::test_needs_sphinx, "
    "test_directive_code.py::test_literal_include_linenos, ::test_linenothreshold, "
    "test_ext_viewcode.py::test_viewcode, test_highlighting.py::test_default_highlight, two "
    "test_intl.py translation tests, test_theming.py::test_theme_api, test_util_i18n.py::"
    "test_format_date). Core suites re-checked after reverting the test patch: "
    "test_domain_py + test_ext_autodoc_autoproperty + test_ext_autodoc → 117 passed / 1 skipped "
    "plus the expected base-form test_pyproperty failure (the official test body is only present "
    "with the dataset test patch).", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9591.diff; A/B failure lists /tmp/f420-{fix,base}.txt; full logs /tmp/full420-{fix,base}.log"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Property ':type:' annotations are now parsed into cross-referenceable "
    "pending_xref nodes, so documented types in property type annotations become links. "
    "Limitations: (1) official verifier not runnable locally → resolved: N/A; (2) the separate "
    "fresh-chat agent launch with visible model picker could not be performed from this "
    "automation session (standing deviation, recorded); (3) no screenshot tooling in-session — "
    "terminal/file evidence only; (4) pyarrow/pandas-free parquet read caveat applies to "
    "metadata extraction (jsonl mirror used); (5) clone emitted the known non-fatal "
    "wrongenc.inc encoding warnings (checkout extraction artifact, not source corruption).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9591 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9591", "9ed054279aef", "Finished", "N/A", "15 m 23 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")