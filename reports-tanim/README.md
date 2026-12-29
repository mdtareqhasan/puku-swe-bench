# reports-tanim — Supporting Evidence Artifacts

This directory holds the per-task **supporting evidence** for the benchmark
reports published at the repository root (`task-401-Report.pdf` … `task-500-Report.pdf`).
The PDF reports themselves live at the repository root and are preserved unchanged.

## Contents

| File pattern | Purpose |
|---|---|
| `agent-patch-<instance>.diff` | The exact agent-produced source patch for each task (`git diff` at the end of that task's solving run, source files only — official test-patch changes, where applied for verification, were reverted before saving). |
| `evidence-<instance>/` | Per-task official test patch, verbatim problem statement, source patch, prediction, local A/B outputs, and official verifier report/logs where available. |
| `sphinx-doc__sphinx-<instance>-changes.zip` | Lightweight ZIP of the changed source fixture/target files captured from the task workspace. |
| `sandbox-changes-9461.zip`, `reports-sphinx-doc__sphinx-8120-workspace.zip` | Additional workspace snapshots kept for tasks 419 and 401 respectively. |

## Verifier note

The official SWE-bench Docker evaluation harness was unavailable for positions
401–452, so their `resolved` values are **N/A**. Positions 453–500 were run
through the official harness and their actual reports are archived under
`evidence-<instance>/`. No verifier result is fabricated anywhere in this repository.

## Reconstructing the full workspaces

The complete task workspaces (full clones at each base commit, virtual environments,
full test logs) are kept locally under
`workspaces-tanim/task-<NNN>/` in the benchmarking workspace and are intentionally
not committed (size and reproducibility reasons). Each workspace can be rebuilt from
public information:

```bash
git clone <repository-url> workspaces-tanim/task-<NNN>
cd workspaces-tanim/task-<NNN>
git checkout <base-commit>   # see TASK_ALLOCATION.md for the exact SHA
```

See [`../docs/REPRODUCIBILITY.md`](../docs/REPRODUCIBILITY.md) for the full
environment and reconstruction procedure.