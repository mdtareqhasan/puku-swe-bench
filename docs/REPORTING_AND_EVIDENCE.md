# Reporting and Evidence

## What is published per task

| Artifact | Location | Content |
|---|---|---|
| `task-<NNN>-Report.pdf` | repository root | The professional PDF report: task metadata, fix description, F2P/P2P evidence, regression A/B results, environment, outcome, and the actual official verifier value or N/A. |
| `agent-patch-<NNNN>.diff` | [`reports-tanim/`](../reports-tanim/) | Exact source-only `git diff` of the agent's change at the end of the run (test-patch changes applied for verification were reverted first). |
| `evidence-<instance>/` | [`reports-tanim/`](../reports-tanim/) | Per-task official test patch, problem statement, A/B outputs, prediction, and official verifier report/logs where the harness was available. |
| `sphinx-doc__sphinx-<NNNN>-changes.zip` | [`reports-tanim/`](../reports-tanim/) | Lightweight ZIP of changed source/fixture files from the task workspace. |
| Manifest entry | [`TASK_ALLOCATION.md`](../TASK_ALLOCATION.md) | Full row: base commit, verification method, timestamps, fix summary, test evidence, publication commit hash, and remote md5 check. |
| Report generator | [`dataset-tanim/`](../dataset-tanim/) | `generate_report_<NNNN>.py` (reportlab) used to produce the PDF, kept for reproducibility. |

## Evidence standards

- **Timestamps:** UTC ISO-8601 start/end per task, captured to
  `workspaces-tanim/task-<NNN>-START.txt` / `-END.txt` locally.
- **F2P evidence:** the exact failing output at base and the passing output
  with the fix (doctest/pytest excerpts embedded in each PDF).
- **Regression evidence:** A/B failure-set comparison (base via `git stash`
  vs. fix), with pre-existing failures listed and network-flaky suites
  explicitly excluded.
- **Publication integrity:** every published PDF was verified byte-identical
  on the remote (md5 recorded in the manifest).

## What is deliberately not published

- Full task workspaces (public repository clones + venvs, ~4.7 GB) — see
  [`workspaces-tanim/README.md`](../workspaces-tanim/README.md) for
  reconstruction.
- The dataset parquet/JSONL working copies (~16 MB) — reproducible from the
  official Hugging Face source.
- Any virtual environments, caches, or temporary files (see `.gitignore`).