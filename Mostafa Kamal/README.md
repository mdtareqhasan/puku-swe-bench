# Puku Editor × SWE-bench Verified — Mostafa Kamal

Tasks **201–300** (SWE-bench Verified, Hugging Face dataset order). This folder holds one report per tested task plus a summary.

- **Start here:** [benchmark-summary.md](benchmark-summary.md) — scoreboard and the list of tested tasks
- **Per-task proof:** `proof-of-work/<task>-<instance_id>/` — `report.md`, screenshots (`201.png`, `202.png`, `202.1.png`, …), `fix.diff`, `official-report.json`
- **Invalid or discarded attempts (kept for transparency):** `invalid-attempts/`

## Test setup

| Item | Value |
|---|---|
| Machine | Kali Linux installed on a dedicated SSD (not a VM) |
| Editor | Puku Editor 1.110.33 (staging build) |
| Model | Qwen 4, effort High as shown in the model picker |
| Grading | Official SWE-bench harness (`swebench.harness.run_evaluation`) in Docker |

## Why the runs are kept clean (isolation)

The editor runs with **Run Everything** enabled, so it can execute commands without asking. To keep each run pure and safe:

1. **Separate Linux user `bench`.** The editor is only ever used inside this account. It has no `sudo`, is not in the `docker` group, and has none of my personal files, SSH keys, browser sessions or notes.
2. **My normal account is locked down** (`chmod 700 $HOME`), so the `bench` user cannot read it.
3. **Clean workspace per task.** Each task is a fresh `git init` of the project at the task's `base_commit`, fetched with `--depth 1`. The upstream fix is not in the history, and the gold patch / test patch fields of the dataset are never opened.
4. **A fresh chat for every task**, with only the original `prompt.txt` pasted. No hints, no approvals, no retries.
5. **One-way hand-over.** `bench` writes its result (patch, timing, screenshots) to a drop folder; grading is done afterwards from my normal account, never inside the editor's account.
6. **Grading is independent of the editor.** A task counts as passed only if the harness reports `resolved: True`. The editor saying "fixed" does not count.

### Planned extra isolation
For stricter purity I am considering running the benchmark on a second Kali user (or a separate machine) that is reset between batches, so no chat history, remembered folders or caches carry over from one task to the next. This is **not** in effect yet; when it is, it will be noted here and in the affected reports.

## Procedure per task

1. `fetch_tasks.py` downloads the task (prompt + repo at `base_commit`).
2. As `bench`: open the task's `repo` folder in Puku, confirm the folder name shown in Puku's bottom bar, start a new chat, check model and Run Everything, paste the prompt, press Send.
3. `run_task.sh` records start/end (UTC), takes screenshots at Send and at the end, and saves `fix.diff`.
4. `grade.py` runs the Docker harness and generates the report and the summary.

## Rules followed
- One attempt per task; failures are recorded, never retried to get a pass.
- Looking up the upstream fix is recorded; such a run is excluded from unaided scores.
- Times are UTC. Screenshots are named after the task: `202.png`, then `202.1.png`, `202.2.png`, …

## Incident log

| Task | What happened | Handling |
|---|---|---|
| 202 `django__django-15629` | First attempt (2026-12-22, ~13:06–13:13 UTC) was run with Puku still open on the previous task's folder (`task201/repo`). The task's own repo was never modified, so the exported patch was empty. The screenshots show the wrong folder in Puku's bottom bar. | The attempt is **invalid (wrong workspace)**, not a model failure. Its evidence is kept in `invalid-attempts/`. Re-run status is stated in `benchmark-summary.md`. `run_task.sh` now warns when the patch is empty and reminds the tester to check the folder name before Send. |
