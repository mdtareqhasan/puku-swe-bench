# reports-tanim — Supporting Evidence Artifacts

This directory holds the per-task **supporting evidence** for the 20 benchmark
reports published at the repository root (`task-401-Report.pdf` … `task-420-Report.pdf`).
The PDF reports themselves live at the repository root and are preserved unchanged.

## Contents

| File pattern | Purpose |
|---|---|
| `agent-patch-<instance>.diff` | The exact agent-produced source patch for each task (`git diff` at the end of that task's solving run, source files only — official test-patch changes, where applied for verification, were reverted before saving). 20 files, one per task. |
| `sphinx-doc__sphinx-<instance>-changes.zip` | Lightweight ZIP of the changed source fixture/target files captured from the task workspace. |
| `sandbox-changes-9461.zip`, `reports-sphinx-doc__sphinx-8120-workspace.zip` | Additional workspace snapshots kept for tasks 419 and 401 respectively. |

## Verifier note

The official SWE-bench Docker evaluation harness was **not** available in the
benchmarking environment. The `resolved` value recorded for every task in
[`../TASK_ALLOCATION.md`](../TASK_ALLOCATION.md) is therefore **N/A**, with local
pytest A/B evidence (and, where a local mirror existed, the official test patch)
documented instead. No verifier result is fabricated anywhere in this repository.

## Reconstructing the full workspaces

The complete task workspaces (full clones at each base commit, virtual environments,
full test logs) are kept locally under
`workspaces-tanim/task-<NNN>/` in the benchmarking workspace and are intentionally
not committed (size and reproducibility reasons). Each workspace can be rebuilt from
public information:

```bash
git clone https://github.com/sphinx-doc/sphinx.git workspaces-tanim/task-<NNN>
cd workspaces-tanim/task-<NNN>
git checkout <base-commit>   # see TASK_ALLOCATION.md for the exact SHA
```

See [`../docs/REPRODUCIBILITY.md`](../docs/REPRODUCIBILITY.md) for the full
environment and reconstruction procedure.