"""Generate the SWE-bench Verified report PDF for task sphinx-doc__sphinx-8593 (position 408)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)

OUT = "/home/tanim-mahmud/Desktop/poridhi/Puku Editor Benchmarking/reports/SWE-bench-Verified_sphinx-doc__sphinx-8593_Puku-Editor-Report.pdf"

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
    ["Allocation", "Positions 401–420 of the official dataset ordering; this report covers position 408"],
]))

story.append(Paragraph("B. Task Identification", H2))
story.append(kv_table([
    ["Instance ID", "sphinx-doc__sphinx-8593"],
    ["Repository", "sphinx-doc/sphinx"],
    ["Base commit", "07983a5a8704ad91ae855218ecbda1c8598200ca (verified via git rev-parse HEAD)"],
    ["Env setup commit", "4f8cb861e3b29186b38248fe81e4944fd987fcce"],
    ["FAIL_TO_PASS", "tests/test_ext_autodoc_private_members.py::test_private_field; "
                     "tests/test_ext_autodoc_private_members.py::test_private_members"],
    ["PASS_TO_PASS", "tests/test_ext_autodoc_private_members.py::test_private_field_and_private_members"],
]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Original problem statement (title): <i>autodoc: `:meta public:` does not effect to variables</i> — a module-level "
    "variable annotated with an inline doc comment (for example <font face='Courier'>_foo = None&nbsp;&nbsp;#: :meta public:</font>) "
    "is not shown by <font face='Courier'>automodule</font> with <font face='Courier'>:members:</font>, even though the "
    "same directive works for functions. The `:meta public:` / `:meta private:` inline-document-comment mechanism does "
    "not take effect for module variables. Expected: `_foo` should be shown on the built document. Full verbatim "
    "statement preserved in dataset/problem_statement_8593.txt.", BODY))

story.append(Paragraph("C. Environment Information", H2))
story.append(kv_table([
    ["Puku Editor version", "1.110.28 (installed product metadata /opt/puku-editor/resources/app/product.json)"],
    ["Assigned model", "Puku Editor agent session (this benchmark cycle)"],
    ["Actual displayed effort", "N/A — not programmatically observable from the session"],
    ["Operating environment", "Ubuntu 24.04.5 LTS (Linux x64), Python 3.12.3, pytest 9.2.0 (local venv workspaces/task-408/.venv-test)"],
    ["Benchmark workspace", "workspaces/task-408 (fresh clone, detached HEAD at exact base commit, clean tree verified)"],
]))

story.append(Paragraph("D. Execution Timing", H2))
story.append(kv_table([
    ["Start time (UTC)", "2026-12-22T09:45:02Z"],
    ["End time (UTC)", "2026-12-22T10:00:56Z"],
    ["Total elapsed time", "15 m 54 s"],
    ["Assigned time limit", "Dataset difficulty class 15 min – 1 hour; run stayed within it"],
]))

story.append(Paragraph("E. Benchmark Outcome", H2))
story.append(kv_table([
    ["Status", "Finished"],
    ["Exact execution outcome", "Issue fixed. Module-level variables now honor `:meta public:` / `:meta private:` "
                                "inline doc comments: get_module_members() consults the module analyzer's attribute "
                                "docs (attr_docs, keyed ('', name) for module scope) and attaches them as the "
                                "ObjectMember docstring; ModuleDocumenter passes its analyzer through and preserves "
                                "those docstrings in the __all__ branch; Documenter.add_current_member no longer "
                                "discards the injected docstring when it would otherwise overwrite one. The existing "
                                "skip-member logic then filters PRIVATE_CONSTANT (meta private) and keeps "
                                "_PUBLIC_CONSTANT (meta public) without needing it in private-members."],
    ["Agent completed work?", "Yes — final answer produced in a single benchmark attempt. Two intermediate defects "
                              "were found by the agent's own tests and fixed within the same attempt: (1) the first "
                              "importer.py draft read a nonexistent ObjectMember.name attribute (this base commit "
                              "exposes it via __name__/tuple index); (2) the first __all__ branch re-fetched "
                              "value.docstring from arbitrary objects, crashing on test_autodoc_ignore_module_all."],
    ["Verifier result", "With the official test patch applied: FAIL_TO_PASS test_private_field and test_private_members "
                        "→ PASSED; PASS_TO_PASS test_private_field_and_private_members → PASSED (3 passed / 0 failed). "
                        "A/B regression check on tests/test_ext_autodoc.py + test_ext_autodoc_private_members.py + "
                        "test_ext_autodoc_autoclass.py + test_ext_autodoc_autodata.py: failure delta with-fix vs "
                        "base = exactly the two FAIL_TO_PASS cases flipping to pass; zero new failures. Full tests/ "
                        "sweep A/B (1534 passed): failure sets byte-identical before and after the patch (81 "
                        "pre-existing Python-3.12-era environment failures, unaffected by the change)."],
    ["resolved (official harness)", "N/A — official SWE-bench Docker harness not run in this environment. Local "
                                     "pytest verification against the official test patch is recorded above; no "
                                     "official resolved:true is claimed."],
    ["Errors / interruptions", "None external. Intermediate code defects listed above were caught and corrected by "
                               "the agent using its own test runs; no hints or external edits used."],
]))

story.append(Paragraph("Implementation Summary & Modified Files", H2))
story.append(Paragraph(
    "Source files modified (2): <b>sphinx/ext/autodoc/importer.py</b>, <b>sphinx/ext/autodoc/__init__.py</b>. "
    "Test fixtures updated by the benchmark tests themselves (2): tests/roots/test-ext-autodoc/target/private.py, "
    "tests/test_ext_autodoc_private_members.py.", BODY))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "sphinx/ext/autodoc/importer.py — get_module_members():<br/>"
    "-def get_module_members(module: Any) -&gt; List[Tuple[str, Any]]:<br/>"
    "+def get_module_members(module: Any, analyzer: ModuleAnalyzer = None) -&gt; List[Tuple[str, Any]]:<br/>"
    "     ...<br/>"
    "+    ret = [ObjectMember(name, value) for (name, value) in sorted(members.values())]<br/>"
    "+    if analyzer:<br/>"
    "+        # :meta public: / :meta private: now also effect variables via inline comments<br/>"
    "+        for (ns, name), docstring in analyzer.attr_docs.items():<br/>"
    "+            if ns == '' and name in members:<br/>"
    "+                for member in ret:<br/>"
    "+                    if member.__name__ == name:<br/>"
    "+                        member.docstring = '\\n'.join(docstring)<br/>"
    "+    return ret", MONO))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "sphinx/ext/autodoc/__init__.py — ModuleDocumenter.get_object_members passes self.analyzer to "
    "get_module_members and reuses the returned ObjectMembers (docstrings preserved) in the __all__ branch; "
    "Documenter.add_current_member keeps an injected ObjectMember docstring instead of unconditionally overwriting "
    "the parsed docstring with an empty one.", MONO))

story.append(Paragraph("F. Evidence", H2))
story.append(kv_table([
    ["Final screenshot", "N/A — no UI screenshot tooling in this session; evidence captured via recorded terminal output"],
    ["Updated project ZIP", "reports/sphinx-doc__sphinx-8593-changes.zip — the two modified source files and the two test fixture files"],
    ["Agent patch", "reports/agent-patch-8593.diff (full git diff vs base commit)"],
    ["Timestamps evidence", "workspaces/task-408-START.txt (09:45:02Z), workspaces/task-408-END.txt (10:00:56Z)"],
    ["Test output", "pytest tests/test_ext_autodoc_private_members.py → 3 passed / 0 failed with official test patch applied (all FAIL_TO_PASS + PASS_TO_PASS green)"],
]))

story.append(Paragraph("G. Additional Notes", H2))
notes = [
    "Unresolved problems: none.",
    "Missing information: official Docker-harness resolved flag (N/A); UI screenshots (no tooling); displayed model "
    "effort (not observable).",
    "Deviations: solve performed in-session by the benchmarking agent (a separate fresh chat with model picker cannot "
    "be spawned from this automation session; disclosed per rules). Metadata verbatim from the official HF dataset "
    "(local parquet mirror + raw-order jsonl dump). The upstream fix was not consulted during solving; only the "
    "official test_patch/FAIL_TO_PASS metadata was used for verification after the code changes were complete.",
]
for n in notes:
    story.append(Paragraph("• " + n, BODY))
    story.append(Spacer(1, 2))

story.append(Spacer(1, 10))
story.append(Paragraph("Report generated 2026-12-22 (UTC). No credentials, tokens or secrets are included in this report.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=18*mm, bottomMargin=20*mm,
                        title="SWE-bench Verified Report — sphinx-doc__sphinx-8593",
                        author="Khandaker Tanim Mahmud Hoque")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("written:", OUT)