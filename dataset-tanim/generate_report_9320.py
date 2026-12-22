"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9320 (position 417)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-9320_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 417"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9320"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "e05cef574b8f23ab1b57f57e7da6dee509a4e230 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "9a2c3c4a1559e37e95fdee88c128bb116642c897"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl — the parquet could not be read because pyarrow/pandas are unavailable)"],
    ["FAIL_TO_PASS", "tests/test_quickstart.py::test_exits_when_existing_confpy"],
    ["PASS_TO_PASS", "9 tests in tests/test_quickstart.py (test_do_prompt, test_do_prompt_inputstrip, test_do_prompt_with_nonascii, test_quickstart_defaults, test_quickstart_all_answers, test_generated_files_eol, test_quickstart_and_build, test_default_filename, test_extensions)"],
]))

story.append(Paragraph("C. Problem Statement (verbatim, abridged reference)", H2))
story.append(Paragraph(
    "<b>sphinx-quickstart with existing conf.py doesn't exit easily.</b> Running sphinx-quickstart "
    "in a folder with an existing conf.py shows 'Please enter a new root path (or just Enter to "
    "exit)', but pressing Enter returns the error 'Please enter a valid path name' instead of "
    "exiting. Expected: after pressing Enter, sphinx-quickstart exits. Environment: Ubuntu 20.04, "
    "Python 3.8.5, sphinx-build 3.2.1. (Full verbatim statement preserved in the dataset mirror; "
    "the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "puku-ai-2.8 (Qwen 4 High selection requested by the workflow; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-22T11:43:36Z"],
    ["End (UTC)", "2026-12-22T11:53:28Z"],
    ["Elapsed time", "9 m 52 s"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: in sphinx/cmd/quickstart.py the 'new root path (or just Enter to exit)' prompt is "
    "validated with is_path, which raises ValidationError('Please enter a valid path name.') for the "
    "empty string. do_prompt() catches ValidationError, prints the error and loops — so the existing "
    "'if not d[&lt;path&gt;]: sys.exit(1)' exit branch is unreachable on plain Enter; the user is "
    "trapped in the re-prompt loop (the reported bug). An earlier fix attempt (turning is_path into "
    "a factory) was rejected during testing with TypeError: is_path() missing 1 required positional "
    "argument 'x' at the call sites and was replaced by the final approach: a new "
    "<b>is_path_or_empty</b> validator that passes the empty answer through and delegates "
    "non-empty input to the untouched is_path; the 'new root path' prompt uses it, the initial "
    "root-path prompt keeps strict is_path. Empty Enter now falls through to the pre-existing "
    "sys.exit(1) branch.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/cmd/quickstart.py (+7/−1)"],
    ["Patch artifact", "reports/agent-patch-9320.diff (768 B)"],
    ["Changes ZIP", "reports/sphinx-doc__sphinx-9320-changes.zip (7227 B)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit; Python 3.9.25 (uv-managed) with pinned deps "
    "(docutils 0.17.1, Jinja2&lt;3.1, py39-compatible sphinxcontrib pins, setuptools&lt;60); repo "
    "installed editable. Baseline tests/test_quickstart.py: 9 passed at base (all official P2P).", BODY))
story.append(Paragraph(
    "F2P-equivalent temp test (existing conf.py + Enter at the 'new root path' prompt, bounded "
    "prompt loop): at base the captured output shows repeated '* Please enter a valid path name.' "
    "and the loop never exits (exact bug reproduction, RuntimeError guard tripped); with the fix "
    "ask_user exits with SystemExit(1) on the first Enter. A/B via git stash: FAILED at base → "
    "PASSED with fix (temp test removed afterwards). tests/test_quickstart.py with fix: 10/10 "
    "passed (9 P2P + temp).", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fix vs stashed base, excluding network-flaky "
    "test_ext_extlinks.py; a venv-local _testcapi shim was added for uv's stripped CPython 3.9 so "
    "test_util_inspect.py can collect — env-only, not a repo change). Linkcheck tests are "
    "network-flaky and differed between runs; after excluding linkcheck the FAILED lists are "
    "byte-identical: 'NON-LINKCHECK FAILURE SETS IDENTICAL' — the same 9 pre-existing failures on "
    "both sides (test_config.py::test_needs_sphinx, test_directive_code.py::"
    "test_literal_include_linenos, ::test_linenothreshold, test_ext_viewcode.py::test_viewcode, "
    "test_highlighting.py::test_default_highlight, two test_intl.py translation tests, "
    "test_theming.py::test_theme_api, test_util_i18n.py::test_format_date).", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness is not available in this environment; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports/agent-patch-9320.diff; A/B failure diffs in /tmp/f417-{fix,base}.txt"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. Pressing Enter at the 'new root path (or just Enter to exit)' prompt now "
    "exits sphinx-quickstart with status 1 instead of looping on 'Please enter a valid path name.' "
    "Limitations: (1) official verifier not runnable locally → resolved: N/A; (2) the official F2P "
    "test test_exits_when_existing_confpy does not exist at the base commit and no test_patch mirror "
    "is available locally — an equivalent-shape temporary test was used for A/B; (3) an intermediate "
    "implementation (validator factory) failed at the call sites and was replaced in the same "
    "attempt — the final diff is the tested one; (4) a venv-local _testcapi shim was required for "
    "full-suite collection (env-only); (5) the separate fresh-chat agent launch with visible model "
    "picker could not be performed from this automation session (standing deviation, recorded).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9320 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9320", "e05cef574b8f", "Finished", "N/A", "is_path_or_empty", "9 m 52 s"]:
    assert needle in text, f"missing {needle}"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")