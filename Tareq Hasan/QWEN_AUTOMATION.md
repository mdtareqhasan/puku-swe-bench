# Qwen Automation Workflow — SWE-bench Verified (101–200)

One script drives the mechanical work; Qwen (in Puku Editor) does the thinking.
Script: `scripts\10_qwen_workflow.py` in the local Puku-Benchmark project.
Per task: **prepare → fix in editor → test (script) → finish (script)**.
Disk discipline: one task's container+image exist at a time per chat; finish
deletes them before the next task. Batches of 20 (101–120, 122–141, 142–161, ...).

## Phase 1 — Prepare (once per batch, tester/setup)

```cmd
python scripts\10_qwen_workflow.py prepare --range 142-161
REM per task: python scripts\10_qwen_workflow.py prepare --instance-id django__django-14053
```

Per task this runs, in order: workspace at exact base_commit (03) → prompt.txt (05)
→ official image pull + smoke (08) → container start + smoke (09).
Resumable: existing workspace/prompt/image/container are skipped or resumed.
Images are **pulled** (official, from each task's `task.yaml`), never built locally:
`docker pull swebench/sweb.eval.x86_64.django_1776_<id>:latest`.

## Phase 2 — Fix (Qwen, in Puku Editor)

- Fresh chat, workspace folder open, paste `prompts\QWEN_PROMPT.md` (filled +
  problem statement from `prompts\<instance_id>.txt`). **Timing starts at Send:**
  first terminal action is `date -u` for `started_at_utc`.
- One attempt: no hints, no upstream/gold lookups (declare `lookup_upstream_fix`
  yes/no at the end), no editing tests to pass, no commits, no host venvs.
- Minimal fix in the workspace only.

## Phase 3 — Test (Qwen calls the script)

```cmd
python scripts\10_qwen_workflow.py test --instance-id django__django-14053 --tests "expressions aggregation"
```

- Runs inside the pre-started container `qwen-<instance_id>` (workspace mounted
  at `/testbed`): `conda run -n testbed python tests/runtests.py <LABELS> -v 2`.
- Labels are Django test modules Qwen found by searching `tests/` — narrow first,
  then broader. Full output is appended to `evidence\<instance_id>\test-output.txt`.
- Exit code = test exit code. Re-running after fixing own failures is allowed
  (same attempt). Host Python verification does **not** count.

## Phase 4 — Finish (Qwen writes JSON, script does the rest)

Qwen records `finished_at_utc` (`date -u`), writes a result JSON, then:

```cmd
python scripts\10_qwen_workflow.py finish --instance-id django__django-14053 --result-file evidence\django__django-14053\qwen-result.json
```

JSON schema (required fields):

```json
{
  "status": "Finished | Error | Timed out | Blocked",
  "model": "...", "editor_version": "...", "effort": "...", "time_limit": "...",
  "tester": "Md Tareq Hasan", "lookup_upstream_fix": "yes|no",
  "started_at_utc": "2026-12-22T20:21:07Z", "finished_at_utc": "2026-12-22T21:12:42Z",
  "problem_understood": "...", "solution_summary": "...",
  "tests_summary": "...", "error_message": "N/A", "notes": "..."
}
```

`finish` then, automatically:
1. Builds a complete, verified `evidence\<id>\changes.zip` (Python zipfile,
   `.git`/`.venv*`/`__pycache__` excluded, `testzip()` must pass) + `fix-only.patch`.
2. Generates `result-report.md` (evidence folder + workspace root) from the JSON,
   git diff stat, and the last test-output excerpt.
3. Updates `data\results.csv` (append/update that task's row; elapsed computed
   from the two UTC timestamps) and `metadata\tasks\<id>.json` status.
4. Writes `MISSING_SCREENSHOT.flag.txt` — screenshot stays **pending tester**
   (`evidence\<id>\result.png`); resolved stays `N/A (lead grading)`.
5. Deletes the task container and image and verifies they are gone
   (`--keep-container-image` to skip; `--dry-run` to preview zip/records safely).

## Per-task loop (batch of 20)

For each task: prepare batch once → fresh chat + prompt → fix → script `test`
(narrow, then broader) → script `finish` (deletes container+image, writes
evidence/records) → tester screenshot → delete workspace if batch-deleting →
next task. Never pull the next image before the previous finish completes.

## Troubleshooting

- `container missing` in test phase → run `prepare --instance-id <id>` first.
- Test exit ≠ 0 → output saved in `test-output.txt`; fix within same attempt and
  re-run the script test command. Pre-existing failures: verify at base (stash
  change) and disclose in notes — do not hide them.
- Finish rejects bad status/lookup values → fix the JSON (status must be
  Finished/Error/Timed out/Blocked; lookup must be exactly `yes` or `no`).
- Zip problems → finish rebuilds from the workspace every time; the old
  truncated-tar method is forbidden.
- Windows notes: run from project root in CMD with `.venv` active; harness
  commands need `set PYTHONUTF8=1` (see README).
