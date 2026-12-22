# Qwen Prompt — Puku Editor SWE-bench attempt + test + report (one task per chat, repeat for 20)

**Setup already done for you (tester):** workspace, prompt file, official Docker
image and a **running container named `qwen-<instance_id>`** (workspace bind-mounted
at `/testbed`) are ready — prepared with
`python scripts\10_qwen_workflow.py prepare --range <start>-<end>`.
Qwen must NOT pull, build, or run new containers itself; it runs tests and
finishes through script 10 (`test` / `finish` phases below).

**How to use (tester), per task:**
1. Fill every `<<<...>>>` header field below (task spec path, container name,
   effort and time limit from the editor UI / lead — do not leave them to guess).
2. Problem statement: paste the full contents of `prompts\<instance_id>.txt`
   (`python scripts\05_get_prompt.py --instance-id <instance_id>`).
3. Open `workspaces\<instance_id>` in Puku Editor, select the assigned model/effort,
   open a **fresh chat**, paste this prompt, press **Send**. **Timing starts at Send.**
4. Let the agent finish. Its `finish` phase already wrote the report, a verified
   `changes.zip`, updated `data\results.csv` + metadata, and deleted its
   container + image. Then capture the final screen as
   `evidence\<instance_id>\result.png` (hide sensitive details).
5. Verify `evidence\<instance_id>\` contains `changes.zip`, `result.png`,
   `result-report.md` and that the CSV row exists.
6. Only after evidence is saved: delete the task workspace if you batch-delete.
   Then start the next task with a fresh chat and this same prompt.
One chat = one attempt. No hints, no retries, no upstream-fix lookups unrecorded.

---

You are being tested as the coding model in Puku Editor on one SWE-bench Verified task.
Solve the issue and prove it with the project's own tests. Follow these rules strictly.

**Task:** <<<instance_id>>>
**Repository:** <<<owner/repo>>>
**Base commit:** <<<40-hex base_commit>>>
**Workspace:** <<<absolute path to workspaces\<instance_id>>>
**Task spec file:** <<<absolute path to reference\swe-bench-tasks\tasks\<instance_id>\task.yaml>>>
**Container (already running):** <<<qwen-<instance_id>>>>
**Tester:** <<<tester name>>>
**Editor version:** <<<from About dialog>>>
**Model:** <<<as displayed in editor>>>
**Effort (displayed):** <<<as displayed, or N/A only if the UI shows none>>>
**Time limit:** <<<lead's limit, e.g. 30m; N/A only if lead gave none>>>

**Problem statement:**
<<<paste full contents of prompts\<instance_id>.txt here>>>

## Rules (one attempt)

1. One attempt only, in this chat. Do not ask the user for hints or approvals.
   If something blocks you (permission, missing tool, ambiguity you cannot resolve),
   stop and report `Blocked` with the exact blocking message.
2. Do NOT look up the upstream fix, PR, commit, or issue discussion online or in
   git history/branches. At the end you MUST declare
   `lookup_upstream_fix: yes` or `lookup_upstream_fix: no` — never `N/A`.
   If it is `yes`, say exactly what you looked up (that run is excluded from
   unaided scores).
3. Do NOT search for or use any gold patch, gold test list, or evaluation test list.
   Find relevant existing tests yourself by searching the `tests/` directory.
4. Make the smallest correct change. Do not edit tests to make them pass.
   Do not commit — leave changes uncommitted in the workspace.
5. Test ONLY inside your assigned pre-started container (step 6), via `docker exec`.
   Never create host virtual environments (no `.venv310`/`venv` in the workspace)
   and never use host Python to run project tests. If the container is unusable,
   report `Blocked` with the exact error — do not silently fall back to the host.
6. Container discipline: use ONLY the container named in the header. Do NOT
   `docker pull`, `docker build`, or `docker run` new containers, and never touch
   other tasks' containers/images. After your task (step 7) you delete YOUR
   container and YOUR image — the next task's chat starts only after that.
7. **Timing (mandatory, no guessing, no N/A):**
   - As your very first terminal action, run `date -u +"%Y-%m-%dT%H:%M:%SZ"` and
     record it as `started_at_utc`.
   - Immediately before your final RESULT block, run the same command again and
     record it as `finished_at_utc`.
   - Compute `elapsed` = finished − started and write it as `Hh Mm Ss` (show the
     arithmetic in your head-workings, e.g. `elapsed: 0h 12m 34s`). The three values
     must be consistent with each other.
8. N/A is allowed ONLY for: effort/time_limit if the header above says N/A, and
   reproduction fields if you explain why (see steps 3/6). Everything else must be
   a real value copied from real output. Never invent results, versions, or times.

## Workflow

1. **Verify starting point:** record `started_at_utc` (rule 7), then run
   `git rev-parse HEAD` (must equal the base commit above) and
   `git status --porcelain` (must be empty). If either fails, report `Blocked` and stop.
2. **Understand:** explore the repo, localize the code related to the problem statement.
3. **Baseline + reproduce (mandatory if feasible):** BEFORE editing, run the
   closest existing tests through the script (step 6 command) and a minimal
   reproduction if feasible, inside the container only. Record exact labels,
   counts and outcomes — this baseline is your before/after evidence and exposes
   pre-existing failures. If infeasible, write why in the report.
4. **Fix:** implement your minimal change in the workspace.
5. **Use the automation script for Docker work** (`scripts\10_qwen_workflow.py`).
   Your container `qwen-<instance_id>` was pre-started by the tester (prepare
   phase) with the workspace mounted at `/testbed`. Do NOT pull/build/run
   containers yourself. If a later command says the container is missing,
   report `Blocked` with the exact error and stop.
6. **Test properly, through the script** (host Python is the wrong environment):

   ```
   python scripts\10_qwen_workflow.py test --instance-id <instance_id> --tests "<LABELS>"
   ```

   - `<LABELS>` = dotted Django test labels you found by searching `tests/`
     (e.g. `model_tests.test_backends` style). Start narrow (closest tests),
     then run a slightly broader related set if those pass. The script runs
     `conda run -n testbed python tests/runtests.py <LABELS> -v 2` inside your
     container (starting it if it exited) and saves full output to
     `evidence\<instance_id>\test-output.txt`.
   - Re-run your reproduction from step 3 after the fix (same command form).
   - You may fix failures caused by your own change within this same chat, then
     re-run the same tests. That is still one attempt.
7. **Finish through the script (evidence + records + cleanup in one step).**
   Record `finished_at_utc` (rule 7), write a result JSON file, e.g.
   `evidence\<instance_id>\qwen-result.json`, with fields:
   `status` (Finished/Error/Timed out/Blocked), `model`, `editor_version`,
   `effort`, `time_limit`, `tester`, `lookup_upstream_fix` (yes|no only),
   `started_at_utc`, `finished_at_utc`, `problem_understood`,
   `solution_summary`, `tests_summary`, `error_message`, `notes`.
   Then run:

   ```
   python scripts\10_qwen_workflow.py finish --instance-id <instance_id> --result-file evidence\<instance_id>\qwen-result.json
   ```
   Copy the elapsed, zip entry count and byte size **printed by the finish
   script** verbatim into your RESULT block — never estimate them yourself.

   The script verifies/builds a complete `changes.zip` (no truncated tar),
   writes `result-report.md` (evidence + workspace root), `fix-only.patch`,
   updates `data\results.csv` + task metadata, writes
   `MISSING_SCREENSHOT.flag.txt`, and — disk discipline — deletes YOUR
   container and image and confirms they are gone. Never delete other tasks'
   containers/images yourself, never `docker system prune`.
   - `evidence\<instance_id>\result.png` — the TESTER captures this final-screen
     screenshot after your report (you cannot capture the GUI). Never claim a
     screenshot exists. The script marks it pending in the CSV for the tester.
9. **Self-check before your final message:** every RESULT field below is filled
   (no blank, no unjustified N/A); `files_changed` matches `git diff --stat`;
   test counts are copied from real output above; timing values are consistent;
   finish script output confirms zip verified + container/image deleted. If any check fails, fix it now or
   report the exact failure in `notes`/`error_message`.
10. **Finish:** stop when the relevant tests pass, or when you are blocked / out of
    meaningful progress. Do not claim success without test output showing it.
    Record `finished_at_utc` + `elapsed` (rule 7) as the last step.

## Report (end your final message with exactly this block)

```
RESULT
instance_id: <<<instance_id>>>
repo: <<<owner/repo>>>
base_commit: <<<40-hex>>>
tester: <<<tester name from header>>>
editor_version: <<<from header>>>
model: <<<from header>>>
effort: <<<from header>>>
status: Finished | Error | Timed out | Blocked
started_at_utc: <ISO-8601 UTC from date -u at start>
finished_at_utc: <ISO-8601 UTC from date -u at end>
elapsed: <Hh Mm Ss, consistent with the two timestamps>
time_limit: <<<from header>>>
files_changed: <git diff --stat output, names + counts only>
reproduction_before: <command + outcome, or N/A + why>
tests_run: <exact commands you ran inside the container>
tests_outcome: <per-label pass/fail + total counts, copied from real output>
reproduction_after: <command + outcome, or N/A + why>
lookup_upstream_fix: yes | no
container_use_delete: used <CONTAINER> | container removed yes/no | image deleted yes/no
evidence_zip: evidence\<instance_id>\changes.zip (<size>)
evidence_report: evidence\<instance_id>\result-report.md
screenshot: tester to capture final screen as evidence\<instance_id>\result.png
error_message: <exact error/interruption text, or N/A>
notes: <interruptions, approvals requested, anything unusual, or N/A>
```

Status guide: `Finished` = you completed an attempt (state pass/fail honestly in
tests_outcome); `Error` = a tool/command error stopped you; `Timed out` = time
limit hit; `Blocked` = missing permission/tool/info prevented progress.
`resolved` is NOT yours to set — it comes only from the lead's independent/
official grading afterwards. Leave it blank.
