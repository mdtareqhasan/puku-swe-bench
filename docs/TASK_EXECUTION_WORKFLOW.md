# Task Execution Workflow

The per-task lifecycle actually followed for every benchmark task:

```mermaid
flowchart TD
  S1["1. Select instance from dataset order (401-500)"] --> S2["2. Verify metadata + base commit exists"]
  S2 --> S3["3. Fresh clone at base commit"]
  S3 --> S4["4. Give agent verbatim problem statement only"]
  S4 --> S5["5. Agent explores, implements, tests"]
  S5 --> S6["6. Save source-only patch + evidence"]
  S6 --> S7["7. Record outcome; verifier = official resolved value or N/A"]
  S7 --> S8["8. Generate PDF report"]
  S8 --> S9["9. Push report to tanim branch; verify remote"]
```

## Stage detail

1. **Selection.** Take the next unexecuted instance from
   `TASK_ALLOCATION.md` order.
2. **Metadata verification.** Confirm `instance_id`, `repo`, `base_commit`,
   `problem_statement`, `FAIL_TO_PASS`, `PASS_TO_PASS` are present and the
   base commit resolves on GitHub (HTTP 200).
3. **Fresh workspace.** `git clone https://github.com/sphinx-doc/sphinx.git`
   and `git checkout <base_commit>`. Create the task venv (system/venv Python
   for tasks 401–412; uv-managed Python 3.9.25 + docutils 0.17.1 for
   413–420, since the base Sphinx code needs ≤3.9).
4. **Independent execution.** Hand the agent only the problem statement. No
   hints, no gold patch, no upstream fix commits.
5. **Solve.** The agent investigates, reproduces the bug, implements a
   minimal fix, and runs the F2P/P2P plus regression suites A/B against the
   base commit.
6. **Evidence capture.** Save the end-of-run `git diff` (source files only;
   any official test-patch application used for verification is reverted
   before saving), the change-set ZIP, and the A/B test evidence into the
   task's report content.
7. **Classification.** Record the execution outcome. The official `resolved`
   value is recorded from the SWE-bench Docker evaluation harness when it is
   available (positions 453–484 onward) and as **N/A** for the earlier cycles where
   it was not — never fabricated.
8. **Reporting.** Generate the task PDF from a
   `dataset-tanim/generate_report_<NNNN>.py` script; publish it at the
   repository root as `task-<NNN>-Report.pdf`.
9. **Publication.** Commit and push to `origin/tanim`, then verify the file
   on the remote (byte-identical download check).