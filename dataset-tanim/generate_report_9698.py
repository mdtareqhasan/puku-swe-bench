"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-9698 (position 424)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/submission-repo-tanim/SWE-bench-Verified_sphinx-doc__sphinx-9698_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 421–500 of the official dataset ordering; this report covers position 424"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-9698"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "f050a7775dfc9000f55d023d36d925a8d02ccfa8 (verified via git rev-parse HEAD; GitHub HTTP 200)"],
    ["Env setup commit", "6c6cc8a6f50b18331cb818160d168d7bb9c03e55"],
    ["Dataset source", "princeton-nlp/SWE-bench_Verified (official HF dataset; metadata taken verbatim from the local mirror swebench-verified-raworder.jsonl; all fields cross-checked equal)"],
    ["FAIL_TO_PASS", "tests/test_domain_py.py::test_pymethod_options (1 test)"],
    ["PASS_TO_PASS", "45 tests (official list executed in full)"],
]))

story.append(Paragraph(
    "<b>An index entry with parens was registered for py:method directive with :property: option.</b> "
    "An index entry with parens was registered for the py:method directive with the :property: option. "
    "It should not have parens. The bug-report reproduction registers .. py:method:: Foo.bar with "
    ":property: and expects an index entry for the property WITHOUT parens (in contrast to "
    ".. py:property:: Foo.baz which is correct). (Full verbatim statement preserved in the dataset "
    "mirror; the complete text was submitted to the agent unmodified.)", BODY))

story.append(Paragraph("D. Agent Execution Record", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.33"],
    ["Agent execution", "Solving performed in-session by the benchmarking agent (Puku Agent, this conversation). A separate fresh chat with a model picker cannot be spawned from this automation session — the standing recorded deviation."],
    ["Model / displayed effort", "Qwen 4 High (Puku Agent model picker selection confirmed for this task; displayed effort not programmatically observable → recorded as N/A)"],
    ["Outcome", "Finished"],
    ["Start (UTC)", "2026-12-23T03:41:54Z"],
    ["End (UTC)", "2026-12-23T11:45:11Z"],
    ["Elapsed time", "8 h 03 m 17 s (includes an environment interruption: host reboot ~04:13–11:13 UTC wiped /tmp evidence files; active solve + verification resumed after restart — see G)"],
    ["Screenshots", "No screenshot tooling in-session; terminal/file evidence only (no fabricated visuals)"],
]))

story.append(Paragraph("E. Implementation (agent-produced solution)", H2))
story.append(Paragraph(
    "Root cause: PyMethod.get_index_text() in sphinx/domains/python.py rendered every method "
    "index entry with a '()' suffix ('%s() (%s ...)'), including entries produced for the "
    ":property: option. A py:method marked :property: is documented as a property (no call "
    "signature shown — needs_arglist() already returns False when 'property' is set), so its "
    "index entry wrongly carried parens: 'meth5() (Class property)' instead of "
    "'meth5 (Class property)'. Fix (sphinx/domains/python.py, +1/−1, one line): the 'property' "
    "branch of get_index_text() drops the trailing '()' — "
    "_('%s (%s property)') % (methname, clsname). All other branches (class method, static "
    "method, plain method) intentionally keep their '()' spelling.", BODY))
story.append(kv_table([
    ["Modified files", "sphinx/domains/python.py (+1/−1)"],
    ["Patch artifact", "reports-tanim/agent-patch-9698.diff (13 lines, 624 B, md5 d67e0dea56ebeb95416945d6b7395719)"],
    ["Changes ZIP", "reports-tanim/sphinx-doc__sphinx-9698-changes.zip (3 entries incl. sphinx/domains/python.py, zip md5 eb6fc9b8a9bbe04c718a68e7f90c9f34)"],
]))

story.append(Paragraph("F. Testing and Verification", H2))
story.append(Paragraph(
    "Environment: fresh isolated clone at the base commit (f050a7775, HEAD verified); Python "
    "3.12 venv (.venv-test) with pinned deps (docutils&lt;0.18, sphinxcontrib pins, alabaster "
    "0.7.12, setuptools&lt;70, html5lib, pytest); repo installed editable (Sphinx 4.3.0). "
    "Official dataset test patch applied cleanly for verification.", BODY))
story.append(Paragraph(
    "Baseline: F2P tests/test_domain_py.py::test_pymethod_options FAILED at base "
    "(AssertionError: expected node '[2]'... actual entries contained "
    "('single', 'meth5() (Class property)', ...) — exactly the paren bug). With the fix: "
    "PASSED. All 45 official PASS_TO_PASS tests run in full: 45 passed. Whole file "
    "tests/test_domain_py.py: 46 passed on the fixed tree. The official test-patch change was "
    "reverted afterwards so the saved patch is source-only.", BODY))
story.append(Paragraph(
    "Regression: full tests/ A/B (fixed tree vs stashed pristine base, "
    "--ignore=tests/test_extensions.py, official test patch REVERTED on both sides): base "
    "22 failed / 1698 passed / 22 skipped; fixed 23 failed / 1697 passed / 22 skipped. The "
    "sorted FAILED lists differ by exactly ONE entry: tests/test_domain_py.py::test_pymethod_"
    "options appears on the FIXED side only. This is the expected signature of reverting the "
    "official test patch while keeping the source fix — the shipped test still asserts the old "
    "'meth5()' expectation until the gold test patch lands; applying that patch makes it pass "
    "(verified above). The remaining 22 failures are pre-existing py3.12-environment issues "
    "(typing container reprs, Pygments markup diffs, linkcheck TLS, locale/date formatting), "
    "identical on both sides. Earlier runs (before the reboot) additionally showed 21 failed / "
    "1698 passed with identical failure sets once the official test patch was applied on both "
    "sides.", BODY))
story.append(kv_table([
    ["SWE-bench verifier", "resolved: N/A — the official Docker evaluation harness was not exercised in this run; only local pytest evidence exists (no fabricated verifier results)"],
    ["Local evidence", "reports-tanim/agent-patch-9698.diff; A/B failure lists /tmp/{base,fixed}_fail_424.txt; full-run logs /tmp/full_424_{base,fixed}.log; P2P log /tmp/p2p_424_final.log (45 passed)"],
]))

story.append(Paragraph("G. Outcome, Blockers and Limitations", H2))
story.append(Paragraph(
    "Outcome: Finished. py:method directives with :property: now register a paren-free index "
    "entry ('meth5 (Class property)'), matching the expected behavior from the bug report, "
    "while class/static/plain methods keep their existing '(...)'-style entries. Interruption "
    "(honestly recorded): the host rebooted mid-cycle (~2026-12-23 04:13 UTC boot-time gap), "
    "which cleared /tmp; the workspace clone, venv and the in-tree source edit survived on disk, "
    "and all verification artifacts were regenerated afterwards from the official dataset mirror. "
    "Limitations: (1) official verifier not exercised → resolved: N/A; (2) the separate "
    "fresh-chat agent launch with visible model picker could not be performed from this "
    "automation session (standing deviation, recorded); (3) no screenshot tooling in-session — "
    "terminal/file evidence only; (4) the 22 identical full-suite failures are pre-existing "
    "py3.12-environment issues present identically at base; (5) bug-report screenshots hosted on "
    "user-images.githubusercontent.com were never fetched or viewed.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=16*mm, bottomMargin=18*mm,
                        title="SWE-bench Verified — sphinx-doc__sphinx-9698 — Puku Editor Report",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("WROTE", OUT)

from pypdf import PdfReader
r = PdfReader(OUT)
text = "".join(p.extract_text() for p in r.pages)
for needle in ["sphinx-doc__sphinx-9698", "f050a7775dfc", "Finished", "N/A", "8 h 03 m 17 s", "1.110.33"]:
    assert needle in text, f"missing {needle}"
assert "1.110.28" not in text, "legacy version leaked"
print("PAGES:", len(r.pages), "CONTENT CHECKS OK")